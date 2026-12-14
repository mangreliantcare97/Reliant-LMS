"""A course's material, kept as passages of its own.

Flow held the material in a knowledge base with embeddings, on its own server.
This keeps the same passages in a table on this site: reading order for the
drafter, and a word match for citations. No embedding call, no second server.
"""

import re

import frappe
from frappe import _

CHUNK_SIZE = 1200
# Words this common say nothing about which passage answers a question.
STOP_WORDS = frozenset(
	"the a an and or of to in on for with is are was were be been it its this that these those "
	"you your i we they he she them as at by from not no do does did can could should would "
	"what when where which who whom why how all any".split()
)


def add_source(course: str, title: str, text: str) -> list[str]:
	"""Store one document's text as passages, replacing an earlier copy of it.

	Returns the new rows' names, in reading order.
	"""
	text = " ".join((text or "").split())
	if not text:
		return []
	remove_source(course, title)

	rows = []
	for index, passage in enumerate(split(text)):
		rows.append(
			frappe.get_doc(
				{
					"doctype": "LMS Course Chunk",
					"course": course,
					"source_title": (title or "").strip() or _("Untitled"),
					"chunk_index": index,
					"content": passage,
				}
			)
			.insert()  # nosemgrep: lms-unjustified-ignore-permissions - the caller checked the course
			.name
		)
	return rows


def remove_source(course: str, title: str) -> None:
	"""Drop a source's passages, so re-reading a file does not double it."""
	frappe.db.delete("LMS Course Chunk", {"course": course, "source_title": title})


def sources(course: str) -> list[str]:
	"""The titles this course has material for, in the order they were read."""
	return frappe.get_all(
		"LMS Course Chunk",
		filters={"course": course},
		pluck="source_title",
		order_by="creation asc",
		distinct=True,
	)


def material_text(course: str, limit: int = 9000) -> str:
	"""A fair share of every source, in reading order, so long material is covered
	end to end rather than cut off at the first document."""
	titles = sources(course)
	if not titles:
		return ""
	share = max(limit // len(titles), 400)
	parts = []
	for title in titles:
		text = " ".join(
			frappe.get_all(
				"LMS Course Chunk",
				filters={"course": course, "source_title": title},
				pluck="content",
				order_by="chunk_index asc",
			)
		)
		parts.append(f"[{title}]\n{text[:share]}")
	return "\n\n".join(parts)


def search(course: str, query: str, limit: int = 6) -> list[dict]:
	"""The passages that answer a question, best first.

	Scored by the words they share with the question, rarer words counting more,
	which is enough to cite a policy by the passage that states it.
	"""
	words = _words(query)
	if not words:
		return []

	rows = frappe.get_all(
		"LMS Course Chunk",
		filters={"course": course},
		fields=["source_title", "chunk_index", "content"],
		order_by="chunk_index asc",
	)
	if not rows:
		return []

	# A word in one passage names that passage; a word in every passage names none.
	counts = {word: 0 for word in words}
	for row in rows:
		text = f" {row.content.lower()} "
		for word in words:
			if f" {word} " in text or f" {word}s " in text:
				counts[word] += 1

	scored = []
	for row in rows:
		text = f" {row.content.lower()} "
		score = sum(
			(len(rows) / counts[word])
			for word in words
			if f" {word} " in text or f" {word}s " in text
		)
		if score:
			scored.append((score, row))
	if not scored:
		return []

	scored.sort(key=lambda pair: (-pair[0], pair[1].chunk_index))
	return [
		{"source": row.source_title, "content": row.content}
		for _, row in scored[:limit]
	]


def split(text: str, size: int = CHUNK_SIZE) -> list[str]:
	"""Passages of about `size` characters, cut at a sentence end where one is
	near, so a passage is readable on its own."""
	text = " ".join((text or "").split())
	if not text:
		return []
	passages = []
	start = 0
	while start < len(text):
		end = min(start + size, len(text))
		if end < len(text):
			cut = max(text.rfind(". ", start, end), text.rfind("! ", start, end), text.rfind("? ", start, end))
			# Only honour a sentence end that leaves a usable passage.
			if cut > start + size // 2:
				end = cut + 1
		passages.append(text[start:end].strip())
		start = end
	return [passage for passage in passages if passage]


def _words(query: str) -> list[str]:
	"""The words worth matching: three letters or more, and not a stop word."""
	found = re.findall(r"[a-z0-9]{3,}", (query or "").lower())
	return [word for word in dict.fromkeys(found) if word not in STOP_WORDS]

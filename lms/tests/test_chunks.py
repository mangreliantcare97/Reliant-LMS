# Copyright (c) 2026, Frappe and Contributors
# See license.txt

import frappe

from lms.lms.ai import chunks
from lms.lms.test_helpers import BaseTestUtils


class TestCourseChunks(BaseTestUtils):
	"""A course's material as passages on this site: reading order for the drafter,
	a word match for citations, and no Flow knowledge base."""

	def setUp(self):
		super().setUp()
		frappe.set_user("Administrator")
		hash = frappe.generate_hash(length=6)
		author = self._create_user(
			f"chunks-{hash}@example.com", "Cara", "Creator", ["Course Creator"]
		)
		self.course = self._create_course(title=f"Chunks {hash}", instructor=author.name)

	def _rows(self):
		return frappe.get_all(
			"LMS Course Chunk",
			filters={"course": self.course.name},
			fields=["chunk_index", "content"],
			order_by="chunk_index asc",
		)

	def test_a_document_is_kept_in_reading_order(self):
		text = " ".join(f"Sentence {index} about refunds." for index in range(200))
		names = chunks.add_source(self.course.name, "Refund policy.pdf", text)

		self.assertGreater(len(names), 1)
		rows = self._rows()
		self.assertEqual([row.chunk_index for row in rows], list(range(len(rows))))
		self.assertTrue(rows[0].content.startswith("Sentence 0"))

	def test_reading_a_file_again_replaces_it(self):
		chunks.add_source(self.course.name, "Policy.pdf", "The first version. " * 50)
		chunks.add_source(self.course.name, "Policy.pdf", "The second version.")

		self.assertEqual([row.content for row in self._rows()], ["The second version."])

	def test_material_text_names_each_source(self):
		chunks.add_source(self.course.name, "Policy.pdf", "Refunds take five days.")
		chunks.add_source(self.course.name, "Guide.pdf", "Answer within one day.")

		text = chunks.material_text(self.course.name)

		self.assertIn("[Policy.pdf]", text)
		self.assertIn("Refunds take five days.", text)
		self.assertIn("[Guide.pdf]", text)

	def test_search_finds_the_passage_that_names_the_word(self):
		chunks.add_source(
			self.course.name,
			"Policy.pdf",
			"Refunds are paid within five working days. " * 3 + "The manager signs it.",
		)
		chunks.add_source(self.course.name, "Guide.pdf", "Answer every message within one day.")

		hits = chunks.search(self.course.name, "How long do refunds take?")

		self.assertTrue(hits)
		self.assertIn("five working days", hits[0]["content"])

	def test_the_drafter_reads_these_passages_before_flows(self):
		from lms.lms.ai import course_plan

		chunks.add_source(self.course.name, "Policy.pdf", "Refunds take five days.")

		self.assertIn("Refunds take five days.", course_plan.material_for(self.course))

	def test_search_with_nothing_in_common_returns_nothing(self):
		chunks.add_source(self.course.name, "Policy.pdf", "Refunds take five days.")

		self.assertEqual(chunks.search(self.course.name, "photosynthesis"), [])

	def test_a_short_text_stays_one_passage(self):
		self.assertEqual(chunks.split("One sentence. Two."), ["One sentence. Two."])

	def test_split_cuts_at_a_sentence_end(self):
		sentence = "The manager signs the refund before it is paid out to the customer. "

		passages = chunks.split(sentence * 40, size=1200)

		self.assertGreater(len(passages), 1)
		self.assertTrue(passages[0].endswith("customer."))

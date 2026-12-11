import json

import frappe

# Children first: a submission's table hangs off the submission doctype, and a
# test case hangs off the exercise.
REMOVED_DOCTYPES = (
	"LMS Programming Exercise Submission",
	"LMS Test Case Submission",
	"LMS Programming Exercise",
	"LMS Test Case",
)

PLACEMENT_TABLES = ("LMS Assessment", "LMS Lesson Assessment")


def execute():
	for doctype in REMOVED_DOCTYPES:
		frappe.delete_doc("DocType", doctype, force=True, ignore_missing=True)

	# A placement naming the exercise would outlive the doctype it points at.
	for table in PLACEMENT_TABLES:
		frappe.db.delete(table, {"assessment_type": "LMS Programming Exercise"})

	frappe.db.delete("LMS Sidebar Item", {"name1": "programming_exercises"})

	strip_program_blocks()


def strip_program_blocks():
	"""Drop program blocks from lesson content, keeping the blocks around them.

	No page renders the block once its doctype is gone, but leaving it would plant
	an unopenable assessment in the middle of an otherwise readable lesson.
	"""
	lessons = frappe.get_all(
		"Course Lesson",
		filters={"content": ["is", "set"]},
		fields=["name", "content"],
	)
	for lesson in lessons:
		try:
			content = json.loads(lesson.content)
		except (TypeError, ValueError):
			continue
		if not isinstance(content, dict) or not isinstance(content.get("blocks"), list):
			continue
		blocks = content["blocks"]
		kept = [
			block
			for block in blocks
			if not (isinstance(block, dict) and block.get("type") == "program")
		]
		if len(kept) == len(blocks):
			continue
		content["blocks"] = kept
		frappe.db.set_value(
			"Course Lesson",
			lesson.name,
			"content",
			json.dumps(content, ensure_ascii=False),
			update_modified=False,
		)

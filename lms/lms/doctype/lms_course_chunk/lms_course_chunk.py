# Copyright (c) 2026, Frappe and Contributors
# See license.txt

from frappe.model.document import Document


class LMSCourseChunk(Document):
	"""One passage of a course's material, kept in reading order.

	It replaces nothing on its own: `lms.lms.ai.chunks` writes and reads these, so
	a course's material stays searchable without Flow's knowledge base.
	"""

	pass

import frappe
from frappe.custom.doctype.custom_field.custom_field import delete_custom_fields


def execute():
	"""The LMS is not a job board: drop the "Open to" (Work / Hiring) User field."""
	if frappe.db.exists("Custom Field", "User-open_to"):
		delete_custom_fields({"User": ["open_to"]})
	# Deleting the Custom Field stops at the record; the column and the answers
	# it held stay on tabUser unless it is dropped here too.
	if frappe.db.has_column("User", "open_to"):
		frappe.db.drop_columns("User", ["open_to"])

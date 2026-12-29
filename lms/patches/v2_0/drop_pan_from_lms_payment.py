import frappe


# PAN is an Indian income-tax number. The platform bills learners in the United
# Kingdom, whose tax id is the VAT number already stored on the payment, so the
# field has no meaning here. Nothing reads the column any more.
def execute():
	if frappe.db.has_column("LMS Payment", "pan"):
		frappe.db.drop_columns("LMS Payment", ["pan"])

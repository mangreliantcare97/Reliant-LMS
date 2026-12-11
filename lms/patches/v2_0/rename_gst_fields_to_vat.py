from frappe.model.utils.rename_field import rename_field

# The platform sells to learners in the UK, where the tax on a sale is VAT, not
# the GST this app was written for. rename_field copies each column's values
# into the new name, and does nothing when a site never had the old field, so a
# fresh install, whose tables already carry the new names, is unaffected.
RENAMES = (
	("LMS Settings", "apply_gst", "apply_vat"),
	("LMS Payment", "amount_with_gst", "amount_with_vat"),
	("LMS Payment", "gstin", "vat_number"),
)


def execute():
	for doctype, old_fieldname, new_fieldname in RENAMES:
		rename_field(doctype, old_fieldname, new_fieldname)

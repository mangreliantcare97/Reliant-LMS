import frappe

# The app no longer ships Job Opportunities. Their JSON files are gone, but a site
# that already ran migrate keeps the DocTypes, their tables and the records in
# them; removing the files alone does not delete any of that.
#
# Live Class, Zoom and Google Meet were removed by the same change and are back:
# their DocTypes must NOT be deleted here, or a migrate would drop the tables the
# restored feature reads.
DOCTYPES = (
	"LMS Job Application",
	"Job Opportunity",
)

# Job-only profile fields, once created from install_data/custom_field.json.
USER_FIELDS = (
	"carrer_preference_details",
	"preferred_functions",
	"preferred_location",
	"career_preference_column",
	"preferred_industries",
	"dream_companies",
	"work_environment",
	"attire",
	"collaboration",
	"role",
	"work_environment_column",
	"location_preference",
	"time",
	"company_type",
)


def execute():
	for name in ("New Job Alert",):
		if frappe.db.exists("Notification", name):
			frappe.delete_doc("Notification", name, force=True, ignore_permissions=True)

	if frappe.db.exists("Web Form", "job-opportunity"):
		frappe.delete_doc("Web Form", "job-opportunity", force=True, ignore_permissions=True)

	for fieldname in USER_FIELDS:
		name = frappe.db.exists(
			"Custom Field", {"dt": "User", "fieldname": fieldname, "module": "LMS"}
		)
		if name:
			frappe.delete_doc("Custom Field", name, force=True, ignore_permissions=True)

	for doctype in DOCTYPES:
		if frappe.db.exists("DocType", {"name": doctype, "module": "LMS"}):
			frappe.delete_doc("DocType", doctype, force=True, ignore_permissions=True)

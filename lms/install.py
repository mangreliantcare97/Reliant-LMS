import frappe
from frappe.custom.doctype.custom_field.custom_field import create_custom_fields
from frappe.permissions import add_permission, update_permission_property
from frappe.search.sqlite_search import build_index_in_background

from lms.lms.api import give_discussions_permission
from lms.lms.enrollment_constraints import ensure_enrollment_unique_constraints
from lms.lms.pricing import PLATFORM_CURRENCY
from lms.lms.sidebar import seed_sidebar_items

LEGACY_USER_FIELDS = ["profile_complete"]

# A new site has to work the moment install finishes, with no settings tour and no
# `bench execute`: pounds in every price and print format, invite-only sign-up, live
# classes and guest browsing on. The run is recorded in the site's defaults rather
# than inferred from the values, so a reinstall or a migrate never writes over what
# an admin has since chosen. This is the only place that applies them.
SITE_DEFAULTS_APPLIED = "lms_site_defaults_applied"
# Set `lms_allow_public_signup = 1` in site config for a site that wants open
# sign-up instead of the invite-only default.
PUBLIC_SIGNUP_FLAG = "lms_allow_public_signup"

# System Settings decides amount formatting, the currency symbol print formats use,
# and the date and time formats. Left alone, a new site keeps whatever country and
# currency Frappe guessed, which for a site created without them is not the UK.
SYSTEM_SETTINGS_DEFAULTS = {
	"currency": PLATFORM_CURRENCY,
	"country": "United Kingdom",
	"time_zone": "Europe/London",
}


def after_install():
	apply_site_defaults()
	create_default_records()
	create_lms_custom_fields()
	create_batch_source()
	give_discussions_permission()
	give_user_list_permission()
	give_event_permission()
	ensure_batch_enrollment_index()
	ensure_enrollment_unique_constraints()
	ensure_course_progress_unique_constraint()
	build_search_index()


def apply_site_defaults():
	"""Write the UK defaults a new site starts from. Runs once, at install.

	Idempotent by the `lms_site_defaults_applied` marker: a second call returns
	before it reads or writes a setting, so an admin who turns any of these off
	keeps that choice through every later reinstall and deploy.
	"""
	if frappe.db.get_default(SITE_DEFAULTS_APPLIED):
		return
	enable_platform_currency()
	apply_single_defaults("System Settings", SYSTEM_SETTINGS_DEFAULTS)
	apply_single_defaults("LMS Settings", lms_settings_defaults())
	frappe.db.set_default(SITE_DEFAULTS_APPLIED, "1")


def enable_platform_currency():
	"""A Currency row that exists but is disabled is refused where prices are formatted."""
	if frappe.db.exists("Currency", PLATFORM_CURRENCY):
		frappe.db.set_value("Currency", PLATFORM_CURRENCY, "enabled", 1)


def lms_settings_defaults() -> dict:
	return {
		# The platform sells in pounds only; LMSSettings.validate_currency keeps it so.
		"default_currency": PLATFORM_CURRENCY,
		# Invite-only: a staff member makes the account, or a learner asks for one.
		"disable_signup": 0 if frappe.conf.get(PUBLIC_SIGNUP_FLAG) else 1,
		# Learners browse the catalogue before they enrol.
		"allow_guest_access": 1,
		"show_live_class": 1,
	}


def apply_single_defaults(doctype: str, values: dict) -> None:
	"""Set the given fields of one Single, skipping any this version of it lacks.

	Written field by field, not saved as a document. `bench new-site` leaves the
	mandatory Single fields the setup wizard fills empty -- System Settings' language
	among them -- so a save stops the install with a MandatoryError, and an
	incomplete site has other forms a validator would refuse. These values need
	neither: each is one the doctype accepts as it stands.
	"""
	meta = frappe.get_meta(doctype)
	written = False
	for fieldname, value in values.items():
		if not meta.has_field(fieldname):
			continue
		frappe.db.set_single_value(doctype, fieldname, value)
		written = True
	if written:
		# The values are read back through the cache during the rest of the install.
		frappe.clear_cache(doctype=doctype)


def build_search_index():
	"""Queue the first search index build. Frappe builds it on migrate and every three hours,
	and an install is neither, so a new site would wait up to three hours for search."""
	build_index_in_background()


def ensure_batch_enrollment_index():
	"""Add the composite (batch, member) index on fresh installs, which skip the patch that adds it; idempotent."""
	if not frappe.db.table_exists("LMS Batch Enrollment"):
		return
	frappe.db.add_index("LMS Batch Enrollment", ["batch", "member"])


def ensure_course_progress_unique_constraint():
	"""Fresh installs skip delete_duplicate_course_progress, the patch that adds this; idempotent."""
	if not frappe.db.table_exists("LMS Course Progress"):
		return
	frappe.db.add_unique("LMS Course Progress", ["member", "lesson"])


def after_sync():
	seed_sidebar_items()
	create_lms_roles()
	set_default_certificate_print_format()
	give_lms_roles_to_admin()


def before_uninstall():
	delete_custom_fields()
	delete_lms_roles()


def create_lms_roles():
	create_course_creator_role()
	create_moderator_role()
	create_evaluator_role()
	create_lms_student_role()


def create_course_creator_role():
	if frappe.db.exists("Role", "Course Creator"):
		frappe.db.set_value("Role", "Course Creator", "desk_access", 0)
	else:
		role = frappe.get_doc(
			{
				"doctype": "Role",
				"role_name": "Course Creator",
				"home_page": "",
				"desk_access": 0,
			}
		)
		role.save()


def create_moderator_role():
	if frappe.db.exists("Role", "Moderator"):
		frappe.db.set_value("Role", "Moderator", "desk_access", 0)
	else:
		role = frappe.get_doc(
			{
				"doctype": "Role",
				"role_name": "Moderator",
				"home_page": "",
				"desk_access": 0,
			}
		)
		role.save()


def create_evaluator_role():
	if frappe.db.exists("Role", "Batch Evaluator"):
		frappe.db.set_value("Role", "Batch Evaluator", "desk_access", 0)
	else:
		role = frappe.new_doc("Role")
		role.update(
			{
				"role_name": "Batch Evaluator",
				"home_page": "",
				"desk_access": 0,
			}
		)
		role.save()


def create_lms_student_role():
	if frappe.db.exists("Role", "LMS Student"):
		frappe.db.set_value("Role", "LMS Student", "desk_access", 0)
	else:
		role = frappe.new_doc("Role")
		role.update(
			{
				"role_name": "LMS Student",
				"home_page": "",
				"desk_access": 0,
			}
		)
		role.save()


def set_default_certificate_print_format():
	filters = {
		"doc_type": "LMS Certificate",
		"property": "default_print_format",
	}
	if not frappe.db.exists("Property Setter", filters):
		filters.update(
			{
				"doctype_or_field": "DocType",
				"property_type": "Data",
				"value": "Certificate",
			}
		)

		doc = frappe.new_doc("Property Setter")
		doc.update(filters)
		doc.save()


def load_install_data(filename):
	return frappe.get_file_json(frappe.get_app_path("lms", "install_data", filename))


def create_default_records():
	for filename in ("lms_category.json", "function.json", "industry.json"):
		for record in load_install_data(filename):
			frappe.get_doc(record).insert(ignore_if_duplicate=True)


def create_lms_custom_fields():
	create_custom_fields(load_install_data("custom_field.json"), update=False)


# The name it had while it created only User fields.
create_user_custom_fields = create_lms_custom_fields


def delete_custom_fields():
	for dt, fields in load_install_data("custom_field.json").items():
		fieldnames = [field["fieldname"] for field in fields]
		frappe.db.delete("Custom Field", {"dt": dt, "fieldname": ["in", fieldnames]})
	frappe.db.delete("Custom Field", {"dt": "User", "fieldname": ["in", LEGACY_USER_FIELDS]})


def create_batch_source():
	sources = [
		"Newsletter",
		"LinkedIn",
		"Twitter",
		"Website",
		"Friend/Colleague/Connection",
		"Google Search",
	]

	for source in sources:
		if not frappe.db.exists("LMS Source", source):
			doc = frappe.new_doc("LMS Source")
			doc.source = source
			doc.save()


def give_lms_roles_to_admin():
	roles = ["Course Creator", "Moderator", "Batch Evaluator"]
	for role in roles:
		if not frappe.db.exists("Has Role", {"parent": "Administrator", "role": role}):
			doc = frappe.new_doc("Has Role")
			doc.parent = "Administrator"
			doc.parenttype = "User"
			doc.parentfield = "roles"
			doc.role = role
			doc.save()


def give_user_list_permission():
	doctype = "User"
	create_role(doctype, "Moderator", 0)
	# Select resolves User links and pickers without opening anyone's profile.
	for role in ["Course Creator", "Batch Evaluator"]:
		create_role(doctype, role, 0, read=0)
	create_role(doctype, "System Manager", 1, write=1)


def give_event_permission():
	doctype = "Event"
	roles = ["Moderator", "Batch Evaluator"]
	for role in roles:
		permlevel = 0
		create_role(doctype, role, permlevel, 1, 1)
	create_role(doctype, "System Manager", 0, 1, 1)


def create_role(doctype, role, permlevel, write=0, create=0, read=1):
	if frappe.db.exists("Custom DocPerm", {"parent": doctype, "role": role, "permlevel": permlevel}):
		return

	add_permission(doctype, role, permlevel)
	update_permission_property(doctype, role, permlevel, "select", 1)
	if read == 0:
		update_permission_property(doctype, role, permlevel, "read", 0)

	# Only what the caller asks for: write or create on User would let a role
	# change any account, System Managers' included.
	if write == 1:
		update_permission_property(doctype, role, permlevel, "write", 1)
	if create == 1:
		update_permission_property(doctype, role, permlevel, "create", 1)


def delete_lms_roles():
	roles = ["Course Creator", "Moderator", "Batch Evaluator", "LMS Student"]
	for role in roles:
		if frappe.db.exists("Role", role):
			frappe.db.delete("Has Role", {"role": role})
			frappe.db.delete("Custom DocPerm", {"role": role})
			frappe.db.delete("Role", role)

import inspect
from unittest.mock import patch

import frappe
from frappe.tests import IntegrationTestCase
from frappe.utils.fixtures import sync_fixtures

from lms import install

USER_FIELDS = {
	"country",
	"verify_terms",
	"user_category",
	"cover_image",
	"linkedin",
	"github",
	"twitter",
	"medium",
	"profession",
	"hide_private",
	"education_details",
	"education",
	"work_experience_details",
	"work_experience",
	"internship",
	"certification_details",
	"certification",
	"skill_details",
	"skill",
	"headline",
	"city",
	"college",
	"branch",
	"signup_pending",
}

SEEDED = {
	"LMS Category": ["Web Development", "Business", "Design", "Personal Development", "Finance"],
	"Function": ["Consulting", "Legal", "Product", "Other"],
	"Industry": ["Accounting", "Architecture", "Engineering", "Other"],
}


class TestSiteDefaults(IntegrationTestCase):
	"""A new site arrives configured: pounds, invite-only sign-up, live classes on.

	The values themselves are set by `after_install`, so no bench execute and no
	settings tour is needed on a fresh Frappe Cloud site.
	"""

	def tearDown(self):
		frappe.db.rollback()
		frappe.clear_cache()

	def _unconfigured(self):
		"""The state a fresh site is in: no marker, and none of the values set."""
		frappe.db.delete("DefaultValue", {"defkey": install.SITE_DEFAULTS_APPLIED})
		frappe.db.set_single_value("LMS Settings", "allow_guest_access", 0)
		frappe.db.set_single_value("LMS Settings", "show_live_class", 0)
		frappe.db.set_single_value("LMS Settings", "disable_signup", 0)
		frappe.db.set_single_value("System Settings", "currency", "INR")
		# The marker and the Singles are both read through the cache, which a write
		# to the table alone does not clear.
		frappe.clear_cache()

	def test_a_new_site_gets_the_uk_defaults(self):
		self._unconfigured()

		install.apply_site_defaults()

		self.assertEqual(frappe.db.get_single_value("System Settings", "currency"), "GBP")
		self.assertEqual(frappe.db.get_single_value("LMS Settings", "default_currency"), "GBP")
		self.assertEqual(frappe.db.get_single_value("LMS Settings", "allow_guest_access"), 1)
		self.assertEqual(frappe.db.get_single_value("LMS Settings", "show_live_class"), 1)
		self.assertEqual(frappe.db.get_single_value("LMS Settings", "disable_signup"), 1)

	def test_a_second_run_leaves_an_admin_choice_alone(self):
		self._unconfigured()
		install.apply_site_defaults()
		frappe.db.set_single_value("LMS Settings", "allow_guest_access", 0)

		install.apply_site_defaults()

		self.assertEqual(frappe.db.get_single_value("LMS Settings", "allow_guest_access"), 0)

	def test_public_sign_up_stays_open_when_site_config_asks(self):
		self._unconfigured()
		frappe.conf[install.PUBLIC_SIGNUP_FLAG] = 1
		self.addCleanup(frappe.conf.pop, install.PUBLIC_SIGNUP_FLAG, None)

		install.apply_site_defaults()

		self.assertEqual(frappe.db.get_single_value("LMS Settings", "disable_signup"), 0)

	def test_after_install_applies_them(self):
		self.assertIn("apply_site_defaults()", inspect.getsource(install.after_install))

	def test_install_sets_no_development_flags(self):
		"""The two flags that make a site unsafe to expose, neither written by install."""
		source = inspect.getsource(install)

		self.assertNotIn("ignore_csrf", source)
		self.assertNotIn("developer_mode", source)


def user_field_names():
	return set(
		frappe.get_all(
			"Custom Field",
			filters={"dt": "User", "fieldname": ["in", list(USER_FIELDS)]},
			pluck="fieldname",
		)
	)


class TestInstall(IntegrationTestCase):
	def tearDown(self):
		frappe.db.rollback()
		frappe.clear_cache(doctype="User")

	def test_migrate_keeps_a_deleted_category_deleted(self):
		"""Regression: the fixtures hook (#1025) re-imported deleted categories on every migrate.
		Added for audit finding #67."""
		frappe.get_doc({"doctype": "LMS Category", "category": "Business"}).insert(ignore_if_duplicate=True)
		frappe.db.delete("LMS Category", "Business")

		sync_fixtures("lms")

		self.assertFalse(frappe.db.exists("LMS Category", "Business"))

	def test_migrate_keeps_a_customised_user_field(self):
		"""Regression: the bare Custom Field fixture (#149) reverted User field edits on migrate.
		Added for audit finding #68."""
		if not frappe.db.exists("Custom Field", "User-attire"):
			# The shipped data no longer carries this field, so a site installed from
			# it has no such row. Make one here: the guard is about the edit surviving
			# a migrate, not about the age of the site it runs on.
			frappe.get_doc(
				{
					"doctype": "Custom Field",
					"name": "User-attire",
					"dt": "User",
					"fieldname": "attire",
					"label": "attire",
					"fieldtype": "Data",
				}
			).db_insert()
		frappe.db.set_value("Custom Field", "User-attire", {"label": "Dress code", "hidden": 1})

		sync_fixtures("lms")

		field = frappe.db.get_value("Custom Field", "User-attire", ["label", "hidden"], as_dict=True)
		self.assertEqual((field.label, field.hidden), ("Dress code", 1))

	def test_install_seeds_the_shipped_records(self):
		"""Control: without the fixtures hook (#1025) a fresh install still seeds. Audit finding #67."""
		for doctype, names in SEEDED.items():
			frappe.db.delete(doctype, {"name": ["in", names]})

		install.create_default_records()

		for doctype, names in SEEDED.items():
			for name in names:
				self.assertTrue(frappe.db.exists(doctype, name), f"{doctype} {name}")

	def test_install_creates_every_user_field(self):
		"""Control: without the fixture (#149) a fresh install still gets the fields. Audit finding #68."""
		frappe.db.delete("Custom Field", {"dt": "User", "fieldname": ["in", list(USER_FIELDS)]})

		# The columns are already there, and updatedb commits, which would keep the deletes.
		with patch.object(frappe.db, "updatedb"):
			install.create_lms_custom_fields()

		self.assertEqual(user_field_names(), USER_FIELDS)
		field = frappe.db.get_value(
			"Custom Field", "User-skill", ["fieldtype", "options", "insert_after"], as_dict=True
		)
		self.assertEqual(
			(field.fieldtype, field.options, field.insert_after),
			("Table MultiSelect", "Skills", "skill_details"),
		)

	def test_custom_fields_ship_in_the_shape_create_custom_fields_takes(self):
		"""Loaded as is, so no export keys (name, dt, modified...) and nothing blank."""
		custom_fields = install.load_install_data("custom_field.json")

		self.assertEqual(list(custom_fields), ["User", "Communication"])
		self.assertEqual({field["fieldname"] for field in custom_fields["User"]}, USER_FIELDS)
		self.assertEqual(
			[field["fieldname"] for field in custom_fields["Communication"]], ["lms_batch_announcement"]
		)
		for field in custom_fields["User"] + custom_fields["Communication"]:
			self.assertFalse({"name", "doctype", "dt", "modified", "module"} & field.keys(), field)
			self.assertNotIn(None, field.values(), field)

	def test_uninstall_removes_only_lms_user_fields(self):
		"""Regression: delete_custom_fields (#395) matched fieldnames on every doctype and missed three.
		Added for audit findings #69 and #99."""
		for dt, fieldname in (("ToDo", "city"), ("Note", "branch"), ("ToDo", "twitter")):
			frappe.get_doc(
				{
					"doctype": "Custom Field",
					"name": f"{dt}-{fieldname}",
					"dt": dt,
					"fieldname": fieldname,
					"label": fieldname,
					"fieldtype": "Data",
				}
			).db_insert()

		install.delete_custom_fields()

		self.assertEqual(user_field_names(), set())
		for name in ("ToDo-city", "Note-branch", "ToDo-twitter"):
			self.assertTrue(frappe.db.exists("Custom Field", name), name)

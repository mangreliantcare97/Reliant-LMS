# Copyright (c) 2026, FOSS United and Contributors
# See license.txt

from unittest.mock import patch

import frappe
from frappe.tests import IntegrationTestCase
from frappe.website.doctype.website_settings.website_settings import (
	add_signup_role,
	get_signup_roles,
	remove_signup_role,
)

from lms.lms.user import (
	approve_signup,
	framework_sign_up,
	get_pending_signups,
	reject_signup,
	sign_up,
)

PENDING_EMAIL = "signup-approval-pending@example.com"
MODERATOR_EMAIL = "signup-approval-moderator@example.com"
LEARNER_EMAIL = "signup-approval-learner@example.com"
INSTRUCTOR_EMAIL = "signup-approval-instructor@example.com"


def make_user(email, roles=()):
	user = frappe.get_doc(
		{
			"doctype": "User",
			"email": email,
			"first_name": email.split("@")[0],
			"send_welcome_email": 0,
		}
	).insert(ignore_permissions=True)
	for role in roles:
		user.add_roles(role)
	return user.name


def name_of(email):
	"""User is named by a hash, not by the address, so the address is a filter."""
	return frappe.db.get_value("User", {"email": email}, "name")


class TestSignupApproval(IntegrationTestCase):
	"""A sign-up makes a disabled account, and only staff can turn it on."""

	def setUp(self):
		frappe.set_user("Administrator")
		self.addCleanup(frappe.set_user, "Administrator")
		frappe.db.delete(
			"User",
			{
				"email": (
					"in",
					[PENDING_EMAIL, MODERATOR_EMAIL, LEARNER_EMAIL, INSTRUCTOR_EMAIL],
				)
			},
		)

	def sign_up(self, email=PENDING_EMAIL):
		# The test site keeps sign-ups off; what a sign-up makes is this module's subject.
		with patch("lms.lms.user.is_signup_disabled", return_value=False):
			return framework_sign_up(email=email, full_name="Signup Pending")

	def sign_up_with_password(self, password, email=PENDING_EMAIL):
		# The sign-up page's own endpoint: it takes a password, and looks the country
		# up from the caller's IP, which a run without a request does not have.
		with (
			patch("lms.lms.user.is_signup_disabled", return_value=False),
			patch("lms.lms.user.set_country_from_ip"),
		):
			return sign_up(email, "Signup Pending", True, "", password=password)

	def test_sign_up_leaves_the_account_disabled_and_waiting(self):
		self.assertEqual(
			self.sign_up(),
			(
				1,
				"Your account has been created. An instructor or moderator must activate it before you can sign in.",
			),
		)

		name = name_of(PENDING_EMAIL)
		self.assertEqual(frappe.db.get_value("User", name, "enabled"), 0)
		self.assertEqual(frappe.db.get_value("User", name, "signup_pending"), 1)
		self.assertIn("LMS Student", frappe.get_roles(name))

	def test_sign_up_answers_the_same_for_an_address_that_exists(self):
		self.sign_up()
		self.assertEqual(
			self.sign_up(),
			(0, "We could not create an account with the provided details."),
		)

	def test_a_learner_cannot_activate_an_account(self):
		self.sign_up()
		make_user(LEARNER_EMAIL, ["LMS Student"])
		frappe.set_user(LEARNER_EMAIL)

		with self.assertRaises(frappe.PermissionError):
			approve_signup(name_of(PENDING_EMAIL))

		self.assertEqual(frappe.db.get_value("User", name_of(PENDING_EMAIL), "enabled"), 0)

	def test_a_moderator_activates_an_account_once(self):
		self.sign_up()
		make_user(MODERATOR_EMAIL, ["Moderator"])
		frappe.set_user(MODERATOR_EMAIL)
		name = name_of(PENDING_EMAIL)

		self.assertEqual(approve_signup(name), {"user": name, "status": "Active"})
		self.assertEqual(frappe.db.get_value("User", name, "enabled"), 1)
		self.assertEqual(frappe.db.get_value("User", name, "signup_pending"), 0)
		self.assertIn("LMS Student", frappe.get_roles(name))

		with self.assertRaises(frappe.ValidationError):
			approve_signup(name)

	def test_an_instructor_activates_an_account(self):
		self.sign_up()
		instructor = make_user(INSTRUCTOR_EMAIL, ["Course Creator"])
		frappe.set_user(instructor)

		approve_signup(name_of(PENDING_EMAIL))
		self.assertEqual(frappe.db.get_value("User", name_of(PENDING_EMAIL), "enabled"), 1)

	def test_any_staff_role_reads_the_pending_list(self):
		self.sign_up()
		instructor = make_user(INSTRUCTOR_EMAIL, ["Course Creator"])
		frappe.set_user(instructor)

		pending = get_pending_signups()
		self.assertIn(PENDING_EMAIL, [row.email for row in pending])

	def test_a_learner_cannot_read_the_pending_list(self):
		self.sign_up()
		make_user(LEARNER_EMAIL, ["LMS Student"])
		frappe.set_user(LEARNER_EMAIL)

		with self.assertRaises(frappe.PermissionError):
			get_pending_signups()

	def test_activating_an_account_takes_it_off_the_pending_list(self):
		self.sign_up()
		approve_signup(name_of(PENDING_EMAIL))

		self.assertNotIn(PENDING_EMAIL, [row.email for row in get_pending_signups()])

	def test_a_disabled_account_that_did_not_sign_up_is_not_pending(self):
		name = make_user(LEARNER_EMAIL, ["LMS Student"])
		frappe.db.set_value("User", name, "enabled", 0)

		self.assertNotIn(LEARNER_EMAIL, [row.email for row in get_pending_signups()])

	def test_an_unknown_account_is_reported(self):
		frappe.set_user("Administrator")

		with self.assertRaises(frappe.DoesNotExistError):
			approve_signup("signup-approval-missing@example.com")

	def test_the_learner_signs_in_with_the_password_they_chose(self):
		self.assertEqual(self.sign_up_with_password("Learner@123")[0], 1)
		name = name_of(PENDING_EMAIL)

		# Set at sign-up, so activating the account is all that is left: no mail.
		self.assertTrue(frappe.utils.password.check_password(name, "Learner@123"))
		approve_signup(name)
		self.assertTrue(frappe.utils.password.check_password(name, "Learner@123"))

	def _set_signup_roles(self, roles):
		for role in get_signup_roles():
			remove_signup_role(role)
		for role in roles:
			add_signup_role(role)

	def test_a_staff_role_as_the_signup_role_does_not_make_a_signup_staff(self):
		"""Website Settings' signup roles are an admin's choice, but a sign-up makes
		learners: a site pointed at Moderator must not turn them into moderators."""
		self.addCleanup(self._set_signup_roles, get_signup_roles())
		self._set_signup_roles(["Moderator"])

		self.sign_up_with_password("Learner@123")
		roles = frappe.get_roles(name_of(PENDING_EMAIL))
		self.assertIn("LMS Student", roles)
		self.assertNotIn("Moderator", roles)
		self.assertNotIn("Course Creator", roles)

	def test_a_learner_cannot_add_a_role_to_their_own_account(self):
		self.sign_up()
		name = name_of(PENDING_EMAIL)
		approve_signup(name)
		frappe.set_user(PENDING_EMAIL)

		account = frappe.get_doc("User", name)
		account.append_roles("Moderator")
		with self.assertRaises(frappe.PermissionError):
			account.save(ignore_permissions=True)

		self.assertNotIn("Moderator", frappe.get_roles(name))

	def test_staff_reject_a_sign_up_and_the_account_is_deleted(self):
		self.sign_up()
		name = name_of(PENDING_EMAIL)
		make_user(MODERATOR_EMAIL, ["Moderator"])
		frappe.set_user(MODERATOR_EMAIL)

		self.assertEqual(
			reject_signup(name),
			{"user": name, "email": PENDING_EMAIL, "status": "Rejected"},
		)
		self.assertFalse(frappe.db.exists("User", name))
		self.assertNotIn(PENDING_EMAIL, [row.email for row in get_pending_signups()])

	def test_a_learner_cannot_reject_a_sign_up(self):
		self.sign_up()
		name = name_of(PENDING_EMAIL)
		make_user(LEARNER_EMAIL, ["LMS Student"])
		frappe.set_user(LEARNER_EMAIL)

		with self.assertRaises(frappe.PermissionError):
			reject_signup(name)

		self.assertTrue(frappe.db.exists("User", name))

	def test_an_activated_account_is_not_rejected(self):
		self.sign_up()
		name = name_of(PENDING_EMAIL)
		approve_signup(name)

		with self.assertRaises(frappe.ValidationError):
			reject_signup(name)

		self.assertTrue(frappe.db.exists("User", name))

	def test_staff_can_still_change_roles(self):
		self.sign_up()
		moderator = make_user(MODERATOR_EMAIL, ["Moderator"])
		name = name_of(PENDING_EMAIL)
		frappe.set_user(moderator)

		account = frappe.get_doc("User", name)
		account.append_roles("Course Creator")
		account.save(ignore_permissions=True)

		self.assertIn("Course Creator", frappe.get_roles(name))

	def test_the_pending_list_says_a_password_was_set(self):
		self.sign_up_with_password("Learner@123")

		row = next(row for row in get_pending_signups() if row.email == PENDING_EMAIL)
		self.assertTrue(row["password_set"])

	def test_the_pending_list_says_when_no_password_is_set(self):
		# The framework's own sign-up makes the account without one, so staff know
		# this learner will need a reset link once they are let in.
		self.sign_up()
		name = name_of(PENDING_EMAIL)
		frappe.db.sql(
			"delete from `__Auth` where doctype = 'User' and name = %s and fieldname = 'password'",
			name,
		)

		row = next(row for row in get_pending_signups() if row.email == PENDING_EMAIL)
		self.assertFalse(row["password_set"])

	def test_a_password_shorter_than_the_minimum_makes_no_account(self):
		code, message = self.sign_up_with_password("short")

		self.assertEqual(code, 0)
		self.assertIn("8", message)
		self.assertFalse(name_of(PENDING_EMAIL))

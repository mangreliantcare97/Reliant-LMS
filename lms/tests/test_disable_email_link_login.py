# Copyright (c) 2026, FOSS United and Contributors
# See license.txt

import frappe
from frappe.tests import IntegrationTestCase

from lms.patches.v2_0.disable_login_with_email_link import execute


class TestDisableLoginWithEmailLink(IntegrationTestCase):
	"""A password set at sign-up is the way in; a mailed login link is not."""

	def setUp(self):
		original = frappe.db.get_single_value("System Settings", "login_with_email_link")
		self.addCleanup(
			frappe.db.set_single_value, "System Settings", "login_with_email_link", original
		)

	def test_the_patch_turns_the_option_off(self):
		frappe.db.set_single_value("System Settings", "login_with_email_link", 1)

		execute()

		self.assertEqual(frappe.db.get_single_value("System Settings", "login_with_email_link"), 0)

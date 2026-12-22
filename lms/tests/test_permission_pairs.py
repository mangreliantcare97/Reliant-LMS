# Copyright (c) 2026, FOSS United and Contributors
# See license.txt

import frappe
from frappe.tests import IntegrationTestCase

from lms import hooks

# Doctypes deliberately registered in only one hook. Adding a name here is a
# reviewed decision: state why the other half cannot exist.
PAIR_EXEMPT = {
	# File is a framework doctype; its list surface is governed by frappe core.
	"File",
	# The doctypes carrying `authors` narrow write, delete and child-row create
	# to the people named on the row and pass every read ptype straight through, so
	# there is no read rule for a query condition to mirror. Read is wide on purpose
	# -- one shared library, both authoring roles -- and the student half of it is a
	# different rule. Writing a PQC here to satisfy this test would be a second
	# spelling of that one, and two gates on the same door drift.
	"LMS Quiz",
	"LMS Assignment",
	"LMS Question",
}


class TestPermissionPairs(IntegrationTestCase):
	def test_every_has_permission_hook_has_a_query_condition(self):
		has_perm = set(hooks.has_permission) - PAIR_EXEMPT
		query_cond = set(hooks.permission_query_conditions)
		missing = sorted(has_perm - query_cond)
		self.assertEqual(
			missing,
			[],
			f"has_permission without permission_query_conditions: {missing}. "
			"A has_permission hook is not consulted on list queries, so these "
			"doctypes enforce their rule on the single-doc read and drop it on "
			"the list read.",
		)

	def test_every_query_condition_has_a_has_permission_hook(self):
		has_perm = set(hooks.has_permission)
		query_cond = set(hooks.permission_query_conditions) - PAIR_EXEMPT
		missing = sorted(query_cond - has_perm)
		self.assertEqual(
			missing,
			[],
			f"permission_query_conditions without has_permission: {missing}. "
			"The list read is filtered but the single-doc read is not.",
		)

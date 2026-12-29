"""Create the role-suite accounts and the site settings its specs assume."""

import os

import frappe

SITE = os.environ.get("SITE", "lms.test")

ACCOUNTS = [
	("e2e.moderator@example.com", "Moderator", "Moderator@123", "Moderator"),
	("e2e.creator@example.com", "Creator", "Creator@123", "Course Creator"),
	(
		"e2e.user.evaluator@example.com",
		"Evaluator",
		"Evaluator@123",
		"Batch Evaluator",
	),
	("e2e.student@example.com", "Student", "Student@123", "LMS Student"),
]


def seed_account(email, first_name, password, role):
	name = frappe.db.get_value("User", {"email": email})
	if name:
		user = frappe.get_doc("User", name)
	else:
		user = frappe.get_doc(
			{
				"doctype": "User",
				"email": email,
				"first_name": first_name,
				"user_type": "Website User",
				"send_welcome_email": 0,
			}
		)

	user.enabled = 1
	user.signup_pending = 0
	user.new_password = password
	user.append_roles(role, "LMS Student")
	user.flags.ignore_permissions = True
	user.flags.ignore_password_policy = True

	if user.is_new():
		user.insert()
	else:
		user.save(ignore_permissions=True)


def main():
	frappe.init(site=SITE, sites_path="sites")
	frappe.connect()
	try:
		for email, first_name, password, role in ACCOUNTS:
			seed_account(email, first_name, password, role)

		frappe.db.set_single_value("LMS Settings", "allow_guest_access", 0)
		frappe.db.set_single_value("LMS Settings", "disable_signup", 0)
		frappe.db.set_single_value("Website Settings", "disable_signup", 0)
		frappe.db.set_single_value("LMS Settings", "persona_captured", 1)
		frappe.db.commit()
		frappe.clear_cache()
	finally:
		frappe.destroy()


main()

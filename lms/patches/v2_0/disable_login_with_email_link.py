import frappe


def execute():
	"""Turn off the mailed login link.

	The portal signs people in with the password they chose at sign-up, so a
	link mailed to the address is a second way in nobody here uses. Frappe
	renders the option on /login only while this setting is on, and its
	`send_login_link` endpoint returns early when it is off.
	"""
	frappe.db.set_single_value("System Settings", "login_with_email_link", 0)
	frappe.clear_cache()

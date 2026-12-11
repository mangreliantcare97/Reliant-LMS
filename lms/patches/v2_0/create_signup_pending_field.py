import frappe

from lms.install import create_lms_custom_fields


def execute():
	# create_custom_fields(update=False) only adds what a site is missing, so this is
	# safe on a site that already has every other field in install_data.
	create_lms_custom_fields()
	frappe.clear_cache()

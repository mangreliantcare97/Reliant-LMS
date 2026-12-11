import frappe

from lms.lms.pricing import PLATFORM_CURRENCY

# Where a currency is stored on a document that prices something. LMS Payment is
# deliberately absent: its rows record what a buyer was charged, so they are
# history rather than configuration.
CURRENCY_DOCTYPES = ("LMS Course", "LMS Batch", "LMS Coupon", "LMS Price")


def execute():
	"""The platform sells to learners in the UK only and bills in GBP, so every
	price it stores is in GBP. Rows that named another currency (Frappe filled
	USD into free courses and batches) keep their amount and take the platform
	currency; no conversion is attempted, because the platform never quoted
	another one."""
	frappe.db.set_value("Currency", PLATFORM_CURRENCY, "enabled", 1)
	frappe.db.set_single_value("LMS Settings", "default_currency", PLATFORM_CURRENCY)
	for doctype in CURRENCY_DOCTYPES:
		# `!=` and `not in` skip NULL, so blank currencies are caught separately.
		frappe.db.set_value(
			doctype,
			{"currency": ["!=", PLATFORM_CURRENCY]},
			"currency",
			PLATFORM_CURRENCY,
			update_modified=False,
		)
		frappe.db.set_value(
			doctype,
			{"currency": ["is", "not set"]},
			"currency",
			PLATFORM_CURRENCY,
			update_modified=False,
		)

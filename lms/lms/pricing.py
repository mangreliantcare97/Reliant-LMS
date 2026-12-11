# Copyright (c) 2026, Frappe and Contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.utils import flt, rounded

FIXED = "Fixed"
PRICE_FIELDS = ["country", "price_type", "amount", "currency", "percent_off"]

# The platform sells to learners in the UK only, so every price it quotes is in
# pounds. This is the only currency it stores or bills in; the pickers no longer
# offer a choice, and validate_currency refuses one on the way in.
PLATFORM_CURRENCY = "GBP"


def get_primary_currency() -> str:
	"""The currency every course, batch, coupon and payment is priced in."""
	return PLATFORM_CURRENCY


def validate_currency(currency: str | None, label: str | None = None) -> None:
	"""Refuse a price in anything but the platform's currency. A blank one is
	allowed: it takes the platform currency wherever it is resolved."""
	if currency and currency != PLATFORM_CURRENCY:
		frappe.throw(
			_("{0} must be in {1}, the only currency this platform bills in.").format(
				label or _("The currency"), PLATFORM_CURRENCY
			)
		)


def get_price(
	doctype: str, name: str, amount: float, currency: str, enabled: bool, country: str | None = None
) -> tuple:
	"""What a buyer billed in `country` pays: their country's subsidized price when
	the switch is on and their IP is in that country too, else the regular price.
	`country` defaults to the session user's billing country."""
	from lms.lms.utils import get_billing_country, get_country_code

	if not enabled:
		return amount, currency
	country = get_billing_country(country)
	row = frappe.db.get_value(
		"LMS Price",
		{"parenttype": doctype, "parent": name, "country": country or ""},
		PRICE_FIELDS,
		as_dict=True,
	)
	# The billing country is declared by the buyer, so a lower price also needs their IP there.
	if not row or country != get_country_code():
		return amount, currency
	if row.price_type == FIXED:
		return flt(row.amount), row.currency or currency
	return get_percent_price(amount, row.percent_off), currency


def get_percent_price(amount: float, percent_off: float) -> float:
	"""Whole units, rounded half up as the Settings preview does, so the charge matches what was shown."""
	return rounded(flt(amount) * (100 - flt(percent_off)) / 100, 0, "Commercial Rounding")


def validate_prices(doc, amount: float, currency: str | None) -> None:
	"""One row per country, each in the platform currency and with a usable value
	below the regular price."""
	validate_currency(currency, _("The price"))
	seen = set()
	for row in doc.get("prices") or []:
		if row.country in seen:
			frappe.throw(_("Row {0}: {1} has more than one price.").format(row.idx, row.country))
		seen.add(row.country)
		if row.price_type == FIXED:
			row.percent_off = 0
			row.currency = row.currency or currency or PLATFORM_CURRENCY
			validate_currency(
				row.currency, _("Row {0}: the price for {1}").format(row.idx, row.country)
			)
			if flt(row.amount) <= 0:
				frappe.throw(
					_("Row {0}: the price for {1} must be more than zero.").format(row.idx, row.country)
				)
			if row.currency == currency and flt(amount) and flt(row.amount) >= flt(amount):
				frappe.throw(
					_("Row {0}: the price for {1} must be below the regular price.").format(
						row.idx, row.country
					)
				)
		else:
			row.amount = 0
			row.currency = None
			if not 0 <= flt(row.percent_off) < 100:
				frappe.throw(_("Row {0}: the percent off must be from 0 to less than 100.").format(row.idx))
			# A charge of zero would skip the payment gateway and grant access for free.
			if flt(amount) > 0 and get_percent_price(amount, row.percent_off) <= 0:
				frappe.throw(
					_("Row {0}: the price for {1} rounds to zero. Lower the percent off.").format(
						row.idx, row.country
					)
				)

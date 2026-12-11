# Copyright (c) 2026, Frappe and Contributors
# See license.txt

"""Regression: Unsplash calls had no timeout, so a stalled upstream held the web
worker until gunicorn killed it. Guards that each call passes `timeout`."""

from unittest.mock import MagicMock, patch

from frappe.tests import UnitTestCase


class TestUnsplashRequestTimeout(UnitTestCase):
	def test_unsplash_request_passes_timeout(self):
		from lms.unsplash import make_unsplash_request

		# unsplash.py imports requests inside the function, so patch it at source.
		with (
			patch("frappe.db.get_single_value", return_value="access-key"),
			patch(
				"requests.get",
				return_value=MagicMock(raise_for_status=lambda: None, json=lambda: {"results": []}),
			) as mock_get,
		):
			make_unsplash_request("/photos")

		self.assertIn("timeout", mock_get.call_args.kwargs)

	def test_unconfigured_site_makes_no_request(self):
		from lms.unsplash import make_unsplash_request

		with (
			patch("frappe.db.get_single_value", return_value=None),
			patch("requests.get") as mock_get,
		):
			self.assertIsNone(make_unsplash_request("/photos"))

		mock_get.assert_not_called()

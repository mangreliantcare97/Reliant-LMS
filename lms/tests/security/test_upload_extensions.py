# Copyright (c) 2026, Frappe and Contributors
# See license.txt
"""Frappe's upload allowlist (handler.upload_file) runs only for guests and callers
without desk access, so an administrator could still store a .php in the site's
files directory. The rule now lives on the File doctype, for every caller."""

import frappe
from frappe.tests import IntegrationTestCase

from lms.lms.permissions import refuse_executable_upload


class TestExecutableUploadRefused(IntegrationTestCase):
	def test_the_file_hook_is_registered(self):
		before_insert = frappe.get_hooks("doc_events").get("File", {}).get("before_insert")
		self.assertIn("refuse_executable_upload", str(before_insert))

	def test_executable_extensions_are_refused(self):
		# Administrator is the caller core's allowlist lets through.
		frappe.set_user("Administrator")
		for name in (
			"shell.php",
			"page.phtml",
			"module.phar",
			"script.py",
			"run.sh",
			"payload.exe",
			"lib.dll",
			"firmware.bin",
			"start.bat",
			"install.ps1",
			"archive.jar",
			"htaccess.htaccess",
		):
			with self.subTest(file=name), self.assertRaises(frappe.ValidationError):
				refuse_executable_upload(frappe._dict(file_name=name))

	def test_media_and_documents_are_still_allowed(self):
		# SCORM packages, videos and captions are all legitimate LMS uploads.
		for name in (
			"notes.txt",
			"photo.png",
			"talk.mp4",
			"captions.vtt",
			"package.zip",
			"handbook.pdf",
		):
			with self.subTest(file=name):
				self.assertIsNone(refuse_executable_upload(frappe._dict(file_name=name)))

	def test_the_url_is_checked_when_the_filename_is_missing(self):
		with self.assertRaises(frappe.ValidationError):
			refuse_executable_upload(frappe._dict(file_url="/private/files/shell.PHP"))

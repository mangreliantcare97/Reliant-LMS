# Copyright (c) 2026, Frappe and Contributors
# See license.txt

import io

import frappe
from frappe.utils.file_manager import save_file
from pypdf import PdfWriter

from lms.lms.api import attach_custom_certificate, download_certificate
from lms.lms.test_helpers import BaseTestUtils


def blank_pdf() -> bytes:
	"""A real one-page PDF: File validates a `.pdf` upload with pypdf, so a header
	byte string alone is refused before the certificate ever sees it."""
	buffer = io.BytesIO()
	writer = PdfWriter()
	writer.add_blank_page(width=200, height=200)
	writer.write(buffer)
	return buffer.getvalue()


class TestCustomCertificate(BaseTestUtils):
	"""A certificate PDF an evaluator makes by hand belongs to the learner it names
	and to the people who issue certificates. Nobody else reaches the file."""

	@classmethod
	def setUpClass(cls):
		super().setUpClass()
		hash = frappe.generate_hash(length=6)
		cls.creator = cls._create_user(
			f"cccr-{hash}@example.com", "Cara", "Creator", ["Course Creator"]
		)
		cls.evaluator = cls._create_user(
			f"ccev-{hash}@example.com", "Evan", "Evaluator", ["Batch Evaluator"]
		)
		cls._create_evaluator(cls.evaluator.name)
		cls.course = cls._create_course(title=f"Custom Cert {hash}", instructor=cls.creator.name)
		cls._set_evaluator(cls.course.name, cls.evaluator.name)
		frappe.db.set_value("LMS Course", cls.course.name, "enable_certification", 1)

	def setUp(self):
		super().setUp()
		frappe.set_user("Administrator")
		hash = frappe.generate_hash(length=6)
		self.learner = self._create_user(
			f"cclrn-{hash}@example.com", "Lee", "Learner", ["LMS Student"]
		)
		self.outsider = self._create_user(
			f"ccout-{hash}@example.com", "Ola", "Outsider", ["LMS Student"]
		)
		self._create_enrollment(self.learner.name, self.course.name)
		frappe.db.set_value(
			"LMS Enrollment",
			{"member": self.learner.name, "course": self.course.name},
			"progress",
			100,
		)
		self.pdf = save_file("certificate.pdf", blank_pdf(), None, None, is_private=1)
		self.png = save_file("certificate.png", b"not a pdf", None, None, is_private=1)
		frappe.local.response = frappe._dict()

	def _upload(self):
		frappe.set_user("Administrator")
		return attach_custom_certificate(
			member=self.learner.name, file_url=self.pdf.file_url, course=self.course.name
		)

	def test_a_learner_cannot_upload_a_certificate_for_themselves(self):
		frappe.set_user(self.learner.name)
		with self.assertRaises(frappe.PermissionError):
			attach_custom_certificate(
				member=self.learner.name, file_url=self.pdf.file_url, course=self.course.name
			)
		self.assertFalse(frappe.db.exists("LMS Certificate", {"member": self.learner.name}))

	def test_a_learner_cannot_replace_the_pdf_on_their_certificate(self):
		certificate = self._upload()
		frappe.set_user(self.learner.name)
		with self.assertRaises(frappe.PermissionError):
			attach_custom_certificate(
				member=self.learner.name,
				file_url=self.pdf.file_url,
				certificate=certificate["name"],
			)

	def test_an_assigned_evaluator_issues_the_certificate_with_their_pdf(self):
		frappe.set_user(self.evaluator.name)
		result = attach_custom_certificate(
			member=self.learner.name, file_url=self.pdf.file_url, course=self.course.name
		)
		stored = frappe.db.get_value(
			"LMS Certificate",
			result["name"],
			["member", "custom_certificate_file", "template", "published"],
			as_dict=True,
		)
		self.assertEqual(stored.member, self.learner.name)
		self.assertEqual(stored.custom_certificate_file, self.pdf.file_url)
		# The template stays on the row for when the upload is removed.
		self.assertTrue(stored.template)

	def test_a_file_that_is_not_a_pdf_is_refused(self):
		frappe.set_user(self.evaluator.name)
		with self.assertRaises(frappe.ValidationError):
			attach_custom_certificate(
				member=self.learner.name, file_url=self.png.file_url, course=self.course.name
			)
		self.assertFalse(frappe.db.exists("LMS Certificate", {"member": self.learner.name}))

	def test_a_public_upload_is_refused(self):
		public = save_file("shared.pdf", blank_pdf(), None, None, is_private=0)
		frappe.set_user(self.evaluator.name)
		with self.assertRaises(frappe.ValidationError):
			attach_custom_certificate(
				member=self.learner.name, file_url=public.file_url, course=self.course.name
			)

	def test_the_learner_downloads_the_uploaded_pdf(self):
		certificate = self._upload()
		frappe.set_user(self.learner.name)
		download_certificate(certificate["name"])
		self.assertEqual(frappe.local.response.type, "download")
		self.assertTrue(frappe.local.response.filename.endswith(".pdf"))
		self.assertTrue(frappe.local.response.filecontent)

	def test_an_unenrolled_user_cannot_download_another_learners_uploaded_pdf(self):
		certificate = self._upload()
		# Published to the participant page: readable, but not the private file.
		frappe.db.set_value("LMS Certificate", certificate["name"], "published", 1)
		frappe.set_user(self.outsider.name)
		with self.assertRaises(frappe.PermissionError):
			download_certificate(certificate["name"])
		self.assertNotEqual(frappe.local.response.get("type"), "download")

	def test_the_generated_certificate_is_used_when_nothing_was_uploaded(self):
		frappe.set_user("Administrator")
		certificate = self._create_certificate(self.course.name, self.learner.name)
		frappe.set_user(self.learner.name)
		download_certificate(certificate.name)
		self.assertEqual(frappe.local.response.type, "redirect")
		self.assertIn("/certificate?certificate_id=", frappe.local.response.location)

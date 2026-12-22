# Copyright (c) 2026, Frappe and Contributors
# See license.txt
"""Regressions from #2286 (a4a0a76ad): a Course Creator's course archive created users and a
Course Evaluator (granting Batch Evaluator) and added test cases to any exercise.
Added for audit findings #2 and #23 on branch fix/course-import-scope."""

import json
import os
import zipfile

import frappe
from frappe.core.doctype.file.utils import get_content_hash

from lms.lms.api import import_course_from_zip
from lms.lms.test_helpers import BaseTestUtils


class TestCourseImportScope(BaseTestUtils):
	@classmethod
	def setUpClass(cls):
		super().setUpClass()
		cls.hash = frappe.generate_hash(length=6).lower()
		cls.course_creator = cls._create_user(
			f"cis-cc-{cls.hash}@example.com", "Course", "Creator", ["Course Creator"]
		).name
		cls.other_author = cls._create_user(
			f"cis-author-{cls.hash}@example.com", "Exercise", "Author", ["Course Creator"]
		).name
		cls.moderator = cls._create_user(
			f"cis-mod-{cls.hash}@example.com", "Mod", "Erator", ["Moderator", "LMS Student"]
		).name
		cls.student = cls._create_user(
			f"cis-student-{cls.hash}@example.com", "Stu", "Dent", ["LMS Student"]
		).name

	def _archive(
		self, instructor=None, evaluator=None, evaluator_fields=None
	):
		tag = frappe.generate_hash(length=6).lower()
		instructor = instructor or self.course_creator
		instructors = [{"instructor": instructor}]
		course = {
			"title": f"Imported Scope Course {tag}",
			"short_introduction": "x",
			"description": "x",
			"instructors": instructors,
		}
		instructor_email = frappe.db.get_value("User", instructor, "email") or instructor
		if evaluator:
			course["evaluator"] = evaluator
			evaluator_email = frappe.db.get_value("User", evaluator, "email") or evaluator
		path = frappe.get_site_path("private", "files", f"import-scope-{tag}.zip")
		with zipfile.ZipFile(path, "w") as zf:
			zf.writestr("course.json", json.dumps(course))
			zf.writestr(
				"instructors.json",
				json.dumps([{"name": instructor, "email": instructor_email, "first_name": "New"}]),
			)
			if evaluator:
				zf.writestr(
					"evaluator.json",
					json.dumps(
						{
							"doctype": "Course Evaluator",
							"name": evaluator,
							"evaluator": evaluator,
							"email": evaluator_email,
							**(evaluator_fields or {}),
						}
					),
				)
		self.addCleanup(lambda: os.path.exists(path) and os.remove(path))
		return f"/private/files/{os.path.basename(path)}"

	def _import_as(self, user, zip_path):
		upload = self._upload_as(user, zip_path)
		frappe.set_user(user)
		try:
			return import_course_from_zip(upload.file_url)
		finally:
			frappe.set_user("Administrator")

	def _new_email(self):
		return f"cis-new-{frappe.generate_hash(length=6).lower()}@example.com"

	def _instructors(self, course):
		return frappe.get_all("Course Instructor", {"parent": course}, pluck="instructor")

	def _is_batch_evaluator(self, user):
		return bool(frappe.db.exists("Has Role", {"parent": user, "role": "Batch Evaluator"}))

	def _upload_as(self, user, zip_path):
		"""With the bytes, as an upload sends them. A File inserted by url alone is
		re-read from disk, and version-16 decodes most ZIPs as text doing so."""
		with open(frappe.get_site_path(zip_path.lstrip("/")), "rb") as f:
			content = f.read()
		frappe.set_user(user)
		try:
			return frappe.get_doc(
				{
					"doctype": "File",
					"file_name": os.path.basename(zip_path),
					"content": content,
					"is_private": 1,
				}
			).insert(ignore_permissions=True)
		finally:
			frappe.set_user("Administrator")

	def _assert_refused(self, user, file_url):
		courses = frappe.db.count("LMS Course")
		frappe.set_user(user)
		try:
			with self.assertRaises(frappe.PermissionError):
				import_course_from_zip(file_url)
		finally:
			frappe.set_user("Administrator")
		self.assertEqual(frappe.db.count("LMS Course"), courses)

	def test_a_course_creator_cannot_import_another_users_private_zip(self):
		upload = self._upload_as(self.other_author, self._archive(instructor=self.other_author))
		self._assert_refused(self.course_creator, upload.file_url)

	def test_a_course_creator_can_import_a_zip_another_user_uploaded_first(self):
		upload = self._upload_as(self.other_author, self._archive(instructor=self.other_author))
		with open(frappe.get_site_path(upload.file_url.lstrip("/")), "rb") as f:
			content = f.read()
		frappe.set_user(self.course_creator)
		try:
			# The same bytes uploaded again: Frappe gives the new File the earlier upload's url.
			reupload = frappe.get_doc(
				{"doctype": "File", "file_name": "course.zip", "content": content, "is_private": 1}
			).insert()
			self.assertEqual(reupload.file_url, upload.file_url)
			course = import_course_from_zip(reupload.file_url)
		finally:
			frappe.set_user("Administrator")
		self.assertIn(self.course_creator, self._instructors(course))

	def test_a_planted_content_hash_does_not_hand_over_other_bytes(self):
		other = self._archive(instructor=self.other_author)
		with open(frappe.get_site_path(other.lstrip("/")), "rb") as f:
			content = f.read()
		planted = self._upload_as(self.other_author, self._archive(instructor=self.other_author))
		# The owner sets their row's hash to that of a ZIP someone else will upload.
		frappe.db.set_value("File", planted.name, "content_hash", get_content_hash(content))
		frappe.set_user(self.course_creator)
		try:
			reupload = frappe.get_doc(
				{"doctype": "File", "file_name": "course.zip", "content": content, "is_private": 1}
			).insert()
		finally:
			frappe.set_user("Administrator")
		self.assertEqual(reupload.file_url, planted.file_url)
		self._assert_refused(self.course_creator, reupload.file_url)

	def test_an_honest_row_beside_a_planted_hash_does_not_hand_over_other_bytes(self):
		other = self._archive(instructor=self.other_author)
		with open(frappe.get_site_path(other.lstrip("/")), "rb") as f:
			content = f.read()
		honest = self._upload_as(self.other_author, self._archive(instructor=self.other_author))
		frappe.share.add("File", honest.name, self.course_creator, read=1)
		planted = self._upload_as(self.other_author, honest.file_url)
		frappe.db.set_value("File", planted.name, "content_hash", get_content_hash(content))
		frappe.set_user(self.course_creator)
		try:
			reupload = frappe.get_doc(
				{"doctype": "File", "file_name": "course.zip", "content": content, "is_private": 1}
			).insert()
		finally:
			frappe.set_user("Administrator")
		self.assertEqual(reupload.file_url, honest.file_url)
		self._assert_refused(self.course_creator, reupload.file_url)

	def test_a_zip_with_no_uploaded_file_is_refused(self):
		self._assert_refused(self.course_creator, self._archive())

	def test_a_course_creator_import_cannot_grant_batch_evaluator(self):
		course = self._import_as(self.course_creator, self._archive(evaluator=self.student))

		self.assertFalse(self._is_batch_evaluator(self.student))
		self.assertFalse(frappe.db.exists("Course Evaluator", self.student))
		self.assertFalse(frappe.db.get_value("LMS Course", course, "evaluator"))

	def test_a_course_creator_import_creates_no_users(self):
		new_instructor = self._new_email()
		course = self._import_as(self.course_creator, self._archive(instructor=new_instructor))

		self.assertFalse(frappe.db.exists("User", new_instructor))
		self.assertEqual(self._instructors(course), [self.course_creator])

	def test_a_course_creator_import_keeps_existing_instructors(self):
		course = self._import_as(self.course_creator, self._archive(instructor=self.other_author))

		self.assertCountEqual(self._instructors(course), [self.other_author, self.course_creator])

	def test_a_moderator_import_creates_instructors_and_the_evaluator(self):
		new_instructor = self._new_email()
		course = self._import_as(
			self.moderator, self._archive(instructor=new_instructor, evaluator=self.student)
		)

		created_instructor = frappe.db.get_value("User", {"email": new_instructor}, "name")
		self.assertTrue(created_instructor)
		self.assertIn(created_instructor, self._instructors(course))
		self.assertTrue(frappe.db.exists("Course Evaluator", self.student))
		self.assertTrue(self._is_batch_evaluator(self.student))
		self.assertEqual(frappe.db.get_value("LMS Course", course, "evaluator"), self.student)

	def test_a_moderator_import_skips_an_existing_evaluator(self):
		"""An archived evaluator that already exists is skipped, so its bad schedule can't abort the import."""
		frappe.get_doc({"doctype": "Course Evaluator", "evaluator": self.student}).insert(
			ignore_if_duplicate=True
		)
		archive = self._archive(
			evaluator=self.student,
			evaluator_fields={"unavailable_from": "2026-02-01", "unavailable_to": "2026-01-01"},
		)

		course = self._import_as(self.moderator, archive)

		self.assertEqual(frappe.db.get_value("LMS Course", course, "evaluator"), self.student)
		self.assertFalse(frappe.db.get_value("Course Evaluator", self.student, "unavailable_from"))

# Copyright (c) 2026, Frappe and Contributors
# See license.txt

import frappe

from lms.lms.test_helpers import BaseTestUtils
from lms.lms.utils import get_courses


class TestEnrolledProgressFilter(BaseTestUtils):
	"""The Courses tab splits a learner's own courses into In progress and Completed.

	The split is a server filter (`enrolled` + `progress`), so it has to be scoped to
	the caller's own enrolments and to their own progress in each one.
	"""

	@classmethod
	def setUpClass(cls):
		super().setUpClass()
		cls.course = cls._create_course("Progress Filter Course", instructor="Administrator")
		cls.other_course = cls._create_course(
			"Other Progress Filter Course", instructor="Administrator"
		)
		cls.learner = cls._create_user("progress.filter@example.com", "Pat", "Learner", ["LMS Student"])
		cls.other_learner = cls._create_user(
			"progress.other@example.com", "Sam", "Learner", ["LMS Student"]
		)
		cls._create_enrollment(cls.learner.name, cls.course.name)
		cls._create_enrollment(cls.learner.name, cls.other_course.name)
		cls._create_enrollment(cls.other_learner.name, cls.course.name)

	@classmethod
	def _set_progress(cls, member, course, progress):
		frappe.db.set_value("LMS Enrollment", {"course": course, "member": member}, "progress", progress)

	def _listed(self, member, progress):
		frappe.set_user(member)
		try:
			return {course.name for course in get_courses(filters={"enrolled": 1, "progress": progress})}
		finally:
			frappe.set_user("Administrator")

	def test_an_unfinished_course_is_in_progress(self):
		self._set_progress(self.learner.name, self.course.name, 40)
		self.assertIn(self.course.name, self._listed(self.learner.name, "in_progress"))
		self.assertNotIn(self.course.name, self._listed(self.learner.name, "completed"))

	def test_a_finished_course_is_completed(self):
		self._set_progress(self.learner.name, self.course.name, 100)
		try:
			self.assertIn(self.course.name, self._listed(self.learner.name, "completed"))
			self.assertNotIn(self.course.name, self._listed(self.learner.name, "in_progress"))
		finally:
			self._set_progress(self.learner.name, self.course.name, 40)

	def test_the_split_reads_the_callers_progress_not_someone_elses(self):
		"""A course the other learner finished is still in this learner's In progress."""
		self._set_progress(self.learner.name, self.course.name, 40)
		self._set_progress(self.other_learner.name, self.course.name, 100)

		completed = self._listed(self.learner.name, "completed")
		in_progress = self._listed(self.learner.name, "in_progress")

		self.assertNotIn(self.course.name, completed)
		self.assertIn(self.course.name, in_progress)

	def test_the_split_cannot_reach_a_course_the_caller_is_not_enrolled_in(self):
		self._set_progress(self.other_learner.name, self.course.name, 100)
		self.assertNotIn(self.course.name, self._listed(self.learner.name, "completed"))

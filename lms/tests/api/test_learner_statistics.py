import frappe

from lms.lms.api import get_learner_statistics
from lms.lms.test_helpers import BaseTestUtils


class TestLearnerStatistics(BaseTestUtils):
	"""A learner's Statistics page shows their own numbers, never the site's."""

	@classmethod
	def setUpClass(cls):
		super().setUpClass()
		instructor = cls._create_user(
			"ls-instructor@example.com", "Stats", "Instructor", ["Course Creator"]
		).name
		cls.learner = cls._create_user(
			"ls-learner@example.com", "Stats", "Learner", ["LMS Student"]
		)
		cls.other = cls._create_user("ls-other@example.com", "Other", "Learner", ["LMS Student"])
		cls.course = cls._create_course("Statistics Course One", instructor=instructor)
		cls.other_course = cls._create_course("Statistics Course Two", instructor=instructor)
		chapter = cls._create_chapter("Statistics Chapter", cls.course.name)
		cls.lesson = cls._create_lesson("Statistics Lesson", chapter.name, cls.course.name)

		# User docnames are hashes on this Frappe version, so links take `.name`.
		cls._create_enrollment(cls.learner.name, cls.course.name)
		cls._create_enrollment(cls.other.name, cls.other_course.name)
		cls._create_lesson_progress(cls.learner.name, cls.course.name, cls.lesson.name)
		cls._create_certificate(cls.course.name, cls.learner.name)
		cls._set_progress(cls.learner.name, cls.course.name, 40)

	@classmethod
	def _set_progress(cls, member: str, course: str, progress: float):
		enrollment = frappe.db.get_value("LMS Enrollment", {"member": member, "course": course})
		frappe.db.set_value("LMS Enrollment", enrollment, "progress", progress)

	@classmethod
	def _stats(cls, member: str) -> dict:
		frappe.set_user(member)
		return get_learner_statistics()

	def test_returns_the_callers_own_courses_lessons_and_certificates(self):
		stats = self._stats(self.learner.name)

		self.assertEqual(stats["courses"], 1)
		self.assertEqual(stats["in_progress"], 1)
		self.assertEqual(stats["completed"], 0)
		self.assertEqual(stats["lessons_completed"], 1)
		self.assertEqual(stats["certifications"], 1)
		self.assertEqual(stats["average_progress"], 40)
		self.assertEqual([course["name"] for course in stats["my_courses"]], [self.course.name])

	def test_another_learners_course_and_certificate_are_not_counted(self):
		stats = self._stats(self.other.name)

		self.assertEqual(stats["courses"], 1)
		self.assertEqual(stats["lessons_completed"], 0)
		self.assertEqual(stats["certifications"], 0)
		self.assertEqual([course["name"] for course in stats["my_courses"]], [self.other_course.name])

	def test_a_finished_course_counts_as_completed_not_in_progress(self):
		self._set_progress(self.learner.name, self.course.name, 100)

		stats = self._stats(self.learner.name)

		self.assertEqual(stats["completed"], 1)
		self.assertEqual(stats["in_progress"], 0)
		self.assertEqual(stats["average_progress"], 100)

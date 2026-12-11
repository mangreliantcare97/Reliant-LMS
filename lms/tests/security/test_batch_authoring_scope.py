# Copyright (c) 2026, Frappe and Contributors
# See license.txt

"""The Batch Evaluator role grants batch authoring; the batch's own tags decide which batch.

Every check passes the document: frappe.has_permission without one never reaches the
has_permission hook.
"""

import frappe
from frappe.client import set_value
from frappe.utils import nowdate

from lms.lms.api import get_announcements
from lms.lms.permissions import can_author_batch, can_instruct_batch
from lms.lms.test_helpers import BaseTestUtils
from lms.lms.utils import get_batch_details

AUTHORING = ("write", "delete")


class TestBatchAuthoringScope(BaseTestUtils):
	@classmethod
	def setUpClass(cls):
		super().setUpClass()
		frappe.set_user("Administrator")
		hash = frappe.generate_hash(length=6)
		cls.instructor = cls._create_user(
			f"bas-inst-{hash}@example.com", "Ina", "Instr", ["Batch Evaluator", "Course Creator"]
		)
		cls.evaluator = cls._create_user(f"bas-eval-{hash}@example.com", "Eva", "Eval", ["Batch Evaluator"])
		cls.outsider = cls._create_user(
			f"bas-out-{hash}@example.com", "Otto", "Out", ["Batch Evaluator", "Course Creator"]
		)
		cls.moderator = cls._create_user(f"bas-mod-{hash}@example.com", "Mia", "Mod", ["Moderator"])
		cls.student = cls._create_user(f"bas-stu-{hash}@example.com", "Sam", "Stu", ["LMS Student"])
		cls.course_author = cls._create_user(
			f"bas-ca-{hash}@example.com", "Cai", "Author", ["Course Creator"]
		)
		cls.system_manager = cls._create_user(
			f"bas-sm-{hash}@example.com", "Sy", "Manager", ["System Manager"], user_type="System User"
		)

		cls._create_evaluator(cls.evaluator.name)
		course = cls._create_course(title=f"BAS Course {hash}", instructor=cls.course_author.name).name
		cls.batch = cls._create_batch(
			course=course,
			instructor=cls.instructor.name,
			title=f"BAS Batch {hash}",
			evaluator=cls.evaluator.name,
		).name
		cls.outsider_batch = cls._create_batch(
			course=course,
			instructor=cls.outsider.name,
			title=f"BAS Outsider Batch {hash}",
			evaluator=cls.evaluator.name,
		).name
		cls.course_creator_batch = cls._create_batch(
			course=course,
			instructor=cls.course_author.name,
			title=f"BAS Course Creator Batch {hash}",
			evaluator=cls.evaluator.name,
		).name
		# A separate user: tagged as a Batch Course *evaluator* only, no Course
		# Instructor row -- the path can_instruct_batch() cannot see but
		# can_author_batch() can. A distinct user from course_author, because
		# _create_evaluator grants the global Batch Evaluator role as a side
		# effect and would otherwise stop testing a *scoped* Course Creator.
		cls.evaluator_tagged_creator = cls._create_user(
			f"bas-etc-{hash}@example.com", "Eve", "Tag", ["Course Creator"]
		)
		cls._create_evaluator(cls.evaluator_tagged_creator.name)
		cls.evaluator_only_batch = cls._create_batch(
			course=course,
			instructor=cls.outsider.name,
			title=f"BAS Evaluator Only Batch {hash}",
			evaluator=cls.evaluator_tagged_creator.name,
		).name
		frappe.db.set_value("LMS Batch", cls.evaluator_only_batch, "published", 0)

		cls.other_author = cls._create_user(f"bas-oa-{hash}@example.com", "Oli", "Author", ["Course Creator"])
		cls.other_course = cls._create_course(
			title=f"BAS Other Course {hash}", instructor=cls.other_author.name
		).name
		cls.other_quiz = cls._create_quiz(cls._create_quiz_questions(), title=f"BAS Other Quiz {hash}")
		cls._set_authors("LMS Quiz", cls.other_quiz.name, [cls.other_author.name])


	def _can(self, user, doctype, name, ptype):
		return frappe.has_permission(doctype, ptype, doc=frappe.get_doc(doctype, name), user=user)

	def test_an_untagged_evaluator_cannot_author_a_batch(self):
		for ptype in AUTHORING:
			with self.subTest(ptype=ptype):
				self.assertFalse(self._can(self.outsider.name, "LMS Batch", self.batch, ptype))

	def test_an_untagged_evaluator_cannot_retitle_a_batch_through_the_generic_api(self):
		frappe.set_user(self.outsider.name)
		with self.assertRaises(frappe.PermissionError):
			set_value("LMS Batch", self.batch, "title", "Taken over")

		frappe.set_user("Administrator")
		self.assertNotEqual(frappe.db.get_value("LMS Batch", self.batch, "title"), "Taken over")

	def test_adding_yourself_as_instructor_does_not_authorise_the_save(self):
		frappe.set_user(self.outsider.name)
		batch = frappe.get_doc("LMS Batch", self.batch)
		batch.append("instructors", {"instructor": self.outsider.name})
		with self.assertRaises(frappe.PermissionError):
			batch.save()

	def test_editors_and_moderators_can_author_a_batch(self):
		"""A Grader reads the batch but edits nothing; deleting is the owner's or a Moderator's."""
		expected = {
			(self.instructor.name, "write"): True,
			(self.instructor.name, "delete"): False,
			(self.evaluator.name, "write"): False,
			(self.evaluator.name, "delete"): False,
			(self.moderator.name, "write"): True,
			(self.moderator.name, "delete"): True,
		}
		for (user, ptype), allowed in expected.items():
			with self.subTest(user=user, ptype=ptype):
				self.assertEqual(self._can(user, "LMS Batch", self.batch, ptype), allowed)

	def test_an_untagged_evaluator_reads_the_batch_only_while_published(self):
		frappe.db.set_value("LMS Batch", self.batch, "published", 1)
		self.assertTrue(self._can(self.outsider.name, "LMS Batch", self.batch, "read"))
		frappe.db.set_value("LMS Batch", self.batch, "published", 0)
		self.assertFalse(self._can(self.outsider.name, "LMS Batch", self.batch, "read"))

	def test_students_and_guests_cannot_author_a_batch(self):
		for user in (self.student.name, "Guest"):
			with self.subTest(user=user):
				self.assertFalse(self._can(user, "LMS Batch", self.batch, "write"))

	def test_only_an_instructor_is_told_they_can_manage_the_batch(self):
		for user, batch, expected in (
			(self.course_author.name, self.course_creator_batch, True),
			(self.moderator.name, self.batch, True),
			(self.evaluator_tagged_creator.name, self.evaluator_only_batch, False),
		):
			with self.subTest(user=user):
				frappe.set_user(user)
				details = get_batch_details(batch)
				self.assertTrue(details.get("can_manage"))
				self.assertEqual(details.get("can_change_instructors"), expected)

	def test_a_tagged_evaluator_cannot_add_themselves_as_an_instructor(self):
		frappe.set_user(self.evaluator.name)
		batch = frappe.get_doc("LMS Batch", self.batch)
		batch.append("instructors", {"instructor": self.evaluator.name})
		# A Grader may not write the batch at all, let alone its People.
		with self.assertRaises(frappe.PermissionError):
			batch.save()

		frappe.set_user("Administrator")
		self.assertFalse(can_instruct_batch(self.batch, user=self.evaluator.name))

	def test_an_instructor_can_add_a_co_instructor(self):
		frappe.set_user(self.instructor.name)
		batch = frappe.get_doc("LMS Batch", self.batch)
		batch.append("instructors", {"instructor": self.outsider.name})
		batch.save()

		self.assertTrue(can_instruct_batch(self.batch, user=self.outsider.name))

	def test_a_bare_system_manager_keeps_batch_access(self):
		for ptype in AUTHORING:
			with self.subTest(ptype=ptype):
				self.assertTrue(self._can(self.system_manager.name, "LMS Batch", self.batch, ptype))

	def test_a_bare_system_manager_keeps_read_on_an_unpublished_batch(self):
		frappe.db.set_value("LMS Batch", self.outsider_batch, "published", 0)
		self.assertTrue(self._can(self.system_manager.name, "LMS Batch", self.outsider_batch, "read"))
		# get_list, not get_all: get_all runs with ignore_permissions=True by
		# default and would pass even if the query condition hook were broken.
		self.assertTrue(
			frappe.get_list("LMS Batch", filters={"name": self.outsider_batch}, user=self.system_manager.name)
		)

	def test_a_course_creator_cannot_create_a_batch(self):
		doc = frappe.new_doc("LMS Batch")
		self.assertFalse(frappe.has_permission("LMS Batch", "create", doc=doc, user=self.course_author.name))

	def test_an_evaluator_can_create_a_batch(self):
		doc = frappe.new_doc("LMS Batch")
		self.assertTrue(frappe.has_permission("LMS Batch", "create", doc=doc, user=self.outsider.name))

	def test_an_untagged_course_creator_cannot_author_a_batch(self):
		for ptype in AUTHORING:
			with self.subTest(ptype=ptype):
				self.assertFalse(self._can(self.course_author.name, "LMS Batch", self.batch, ptype))

	def test_a_tagged_course_creator_can_author_a_batch(self):
		# Manage, not own: a Moderator or evaluator creates and deletes the batch.
		self.assertTrue(self._can(self.course_author.name, "LMS Batch", self.course_creator_batch, "write"))
		self.assertFalse(self._can(self.course_author.name, "LMS Batch", self.course_creator_batch, "delete"))

	def test_a_tagged_course_creator_can_enrol_a_student(self):
		student = self._create_user(
			f"bas-enrol-{frappe.generate_hash(length=6)}@example.com", "Enn", "Rol", ["LMS Student"]
		)
		frappe.set_user(self.course_author.name)
		enrollment = frappe.new_doc(
			"LMS Batch Enrollment", batch=self.course_creator_batch, member=student.name
		)
		enrollment.insert()
		self.assertEqual(enrollment.batch, self.course_creator_batch)

	def test_an_untagged_course_creator_cannot_enrol_a_student(self):
		student = self._create_user(
			f"bas-noenrol-{frappe.generate_hash(length=6)}@example.com", "Nay", "Rol", ["LMS Student"]
		)
		frappe.set_user(self.course_author.name)
		enrollment = frappe.new_doc("LMS Batch Enrollment", batch=self.batch, member=student.name)
		# has_permission denies the create outright now, before validate_owner()
		# would otherwise raise a ValidationError.
		with self.assertRaises(frappe.PermissionError):
			enrollment.insert()
		frappe.set_user("Administrator")

	def test_a_course_creators_batch_list_is_scoped_to_their_own_tagged_batches(self):
		frappe.db.set_value("LMS Batch", self.batch, "published", 0)
		frappe.db.set_value("LMS Batch", self.course_creator_batch, "published", 0)
		# get_list, not get_all: get_all ignores permissions by default.
		names = frappe.get_list("LMS Batch", pluck="name", user=self.course_author.name)
		self.assertIn(self.course_creator_batch, names)
		self.assertNotIn(self.batch, names)

	# --- LMS Batch Enrollment: scoped to the batches you author -----------------

	def _enrollment_can(self, user, name, ptype):
		return frappe.has_permission(
			"LMS Batch Enrollment", ptype, doc=frappe.get_doc("LMS Batch Enrollment", name), user=user
		)

	def test_a_tagged_course_creator_can_manage_their_own_batchs_enrollment(self):
		enrollment = self._create_batch_enrollment(self.student.name, self.course_creator_batch)
		for ptype in ("read", "write", "delete"):
			with self.subTest(ptype=ptype):
				self.assertTrue(self._enrollment_can(self.course_author.name, enrollment.name, ptype))

	def test_a_tagged_course_creator_cannot_reach_another_batchs_enrollment(self):
		other_student = self._create_user(
			f"bas-oe-{frappe.generate_hash(length=6)}@example.com", "Ova", "Enr", ["LMS Student"]
		)
		enrollment = self._create_batch_enrollment(other_student.name, self.batch)
		for ptype in ("read", "write", "delete"):
			with self.subTest(ptype=ptype):
				self.assertFalse(self._enrollment_can(self.course_author.name, enrollment.name, ptype))

	def test_a_tagged_course_creator_cannot_list_another_batchs_enrollments(self):
		other_student = self._create_user(
			f"bas-ol-{frappe.generate_hash(length=6)}@example.com", "Ola", "Enr", ["LMS Student"]
		)
		enrollment = self._create_batch_enrollment(other_student.name, self.batch)
		names = frappe.get_list(
			"LMS Batch Enrollment", pluck="name", user=self.course_author.name, filters={"batch": self.batch}
		)
		self.assertNotIn(enrollment.name, names)

	def test_an_enrolled_member_reads_their_own_enrollment_row(self):
		member = self._create_user(
			f"bas-self-{frappe.generate_hash(length=6)}@example.com", "Selfa", "Enr", ["LMS Student"]
		)
		frappe.db.set_value("LMS Batch", self.course_creator_batch, "allow_self_enrollment", 1)
		frappe.set_user(member.name)
		enrollment = frappe.new_doc(
			"LMS Batch Enrollment", batch=self.course_creator_batch, member=member.name
		)
		enrollment.insert()
		frappe.set_user("Administrator")
		self.assertTrue(self._enrollment_can(member.name, enrollment.name, "read"))

	def test_a_bare_system_manager_keeps_enrollment_access(self):
		other_student = self._create_user(
			f"bas-sme-{frappe.generate_hash(length=6)}@example.com", "Smea", "Enr", ["LMS Student"]
		)
		enrollment = self._create_batch_enrollment(other_student.name, self.batch)
		for ptype in ("read", "write", "delete"):
			with self.subTest(ptype=ptype):
				self.assertTrue(self._enrollment_can(self.system_manager.name, enrollment.name, ptype))

	def test_moving_an_enrollment_out_of_your_batch_does_not_authorise_the_save(self):
		enrollment = self._create_batch_enrollment(self.student.name, self.course_creator_batch)
		doc = frappe.get_doc("LMS Batch Enrollment", enrollment.name)
		doc.batch = self.batch
		self.assertFalse(
			frappe.has_permission("LMS Batch Enrollment", "write", doc=doc, user=self.course_author.name)
		)

	def test_a_course_creator_can_only_create_an_enrollment_for_a_batch_they_author(self):
		doc = frappe.new_doc("LMS Batch Enrollment", batch=self.batch, member=self.student.name)
		self.assertFalse(
			frappe.has_permission("LMS Batch Enrollment", "create", doc=doc, user=self.course_author.name)
		)
		doc = frappe.new_doc(
			"LMS Batch Enrollment", batch=self.course_creator_batch, member=self.student.name
		)
		self.assertTrue(
			frappe.has_permission("LMS Batch Enrollment", "create", doc=doc, user=self.course_author.name)
		)

	# --- LMS Batch: adding someone else's assessment/course does not authorise it ---

	def test_a_tagged_course_creator_cannot_add_another_authors_quiz_to_their_batch(self):
		batch = frappe.get_doc("LMS Batch", self.course_creator_batch)
		batch.append("assessment", {"assessment_type": "LMS Quiz", "assessment_name": self.other_quiz.name})
		frappe.set_user(self.course_author.name)
		with self.assertRaises(frappe.PermissionError):
			batch.save()
		frappe.set_user("Administrator")

	def test_a_tagged_course_creator_can_add_their_own_quiz_to_their_batch(self):
		quiz = self._create_quiz(
			self._create_quiz_questions(), title=f"BAS Own Quiz {frappe.generate_hash(length=6)}"
		)
		self._set_authors("LMS Quiz", quiz.name, [self.course_author.name])

		batch = frappe.get_doc("LMS Batch", self.course_creator_batch)
		batch.append("assessment", {"assessment_type": "LMS Quiz", "assessment_name": quiz.name})
		frappe.set_user(self.course_author.name)
		batch.save()
		frappe.set_user("Administrator")
		self.assertIn(quiz.name, [row.assessment_name for row in batch.assessment])

	def test_a_tagged_course_creator_cannot_add_another_authors_course_to_their_batch(self):
		batch = frappe.get_doc("LMS Batch", self.course_creator_batch)
		batch.append("courses", {"course": self.other_course})
		frappe.set_user(self.course_author.name)
		with self.assertRaises(frappe.PermissionError):
			batch.save()
		frappe.set_user("Administrator")

	def test_a_moderator_can_still_add_any_assessment_to_a_batch(self):
		batch = frappe.get_doc("LMS Batch", self.course_creator_batch)
		batch.append("assessment", {"assessment_type": "LMS Quiz", "assessment_name": self.other_quiz.name})
		frappe.set_user(self.moderator.name)
		batch.save()
		frappe.set_user("Administrator")
		self.assertIn(self.other_quiz.name, [row.assessment_name for row in batch.assessment])

	# --- get_batch_details: a Batch Course evaluator is a batch admin too ---------

	def test_a_batch_course_evaluator_gets_batch_admin_details(self):
		frappe.set_user(self.evaluator_tagged_creator.name)
		details = get_batch_details(self.evaluator_only_batch)
		frappe.set_user("Administrator")
		self.assertTrue(details.get("can_manage"))
		# The roster's names are login emails, so no caller gets it; a manager gets the count.
		self.assertNotIn("students", details)
		self.assertIn("student_count", details)

	def test_an_outsider_gets_no_details_for_an_unpublished_batch(self):
		# A plain student: unlike self.outsider, holds no Batch Evaluator role.
		frappe.set_user(self.student.name)
		details = get_batch_details(self.evaluator_only_batch)
		frappe.set_user("Administrator")
		self.assertEqual(details, {})

	def test_can_author_batch_recognises_a_batch_course_evaluator(self):
		self.assertTrue(can_author_batch(self.evaluator_only_batch, user=self.evaluator_tagged_creator.name))

	def test_an_untagged_evaluator_gets_no_roster_for_an_unpublished_batch(self):
		"""The global Batch Evaluator role must not open another batch's roster;
		only a tag on the batch (can_author_batch) does."""
		frappe.db.set_value("LMS Batch", self.batch, "published", 0)
		frappe.set_user(self.outsider.name)
		self.assertEqual(get_batch_details(self.batch), {})

	def test_a_tagged_course_creator_reads_their_batchs_announcements(self):
		frappe.set_user(self.course_author.name)
		self.assertIsInstance(get_announcements(self.course_creator_batch), list)

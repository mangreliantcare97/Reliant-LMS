# Copyright (c) 2022, Frappe and contributors
# For license information, please see license.txt

from datetime import date

import frappe
from frappe import _
from frappe.desk.doctype.notification_log.notification_log import make_notification_logs
from frappe.model.document import Document
from frappe.query_builder import Bracket
from frappe.utils import (
	add_days,
	cint,
	get_email_address,
	get_email_addresses,
	get_time,
	getdate,
	nowdate,
)
from pypika.terms import LiteralValue

from lms.lms.people import PeopleTable
from lms.lms.permissions import (
	administrable_assessment_names,
	authored_batch_condition,
	can_author_batch,
	can_instruct_batch,
	courses_authored_by,
	evaluator_role_reads_batch,
	is_site_administrator,
	owns,
)
from lms.lms.pricing import get_primary_currency, validate_prices
from lms.lms.student_view import batch_learners
from lms.lms.telemetry import forget_demo_batch
from lms.lms.utils import (
	delete_discussions,
	format_timezone,
	generate_slug,
	get_assignment_details,
	get_instructors,
	get_lesson_index,
	get_lesson_url,
	get_lms_route,
	get_quiz_details,
	guest_access_allowed,
	update_payment_record,
)

class LMSBatch(Document):
	def before_insert(self):
		# Frappe fills an unset currency with the site's system default, which need
		# not be the one this platform bills in. Every price here is in it.
		self.currency = get_primary_currency()

	def validate(self):
		self._validate_mandatory()
		self.validate_added_assessments_and_courses()
		self.validate_seats_left()
		self.validate_batch_end_date()
		self.validate_batch_time()
		self.validate_duplicate_courses()
		PeopleTable(self).sync()
		self.validate_payments_app()
		self.validate_amount_and_currency()
		validate_prices(self, self.amount, self.currency)
		self.validate_duplicate_assessments()
		self.validate_timetable()
		self.validate_evaluation_end_date()
		self.validate_late_enrollment()

	def on_update(self):
		if self.has_value_changed("published") and self.published:
			frappe.enqueue(send_notification_for_published_batch, batch=self, enqueue_after_commit=True)

	def on_trash(self):
		"""Child tables (instructors, courses, timetable, legends) go with the batch itself."""
		self.validate_no_payments()
		frappe.db.delete("LMS Batch Enrollment", {"batch": self.name})
		frappe.db.delete("LMS Batch Feedback", {"batch": self.name})
		delete_discussions("LMS Batch", self.name)
		# A coupon outlives one of the items it applies to.
		frappe.db.delete("LMS Coupon Item", {"reference_doctype": "LMS Batch", "reference_name": self.name})
		self._unlink_learner_records()

	def after_delete(self):
		forget_demo_batch(self.name)

	def validate_no_payments(self):
		"""Payments are money records, so a batch that has them is kept. Checked before
		anything is deleted; delete_doc would refuse it only after on_trash."""
		payments = frappe.db.count(
			"LMS Payment", {"payment_for_document_type": "LMS Batch", "payment_for_document": self.name}
		)
		if payments == 1:
			frappe.throw(_("This batch has a payment, so it can't be deleted."), frappe.LinkExistsError)
		if payments:
			frappe.throw(
				_("This batch has {0} payments, so it can't be deleted.").format(payments),
				frappe.LinkExistsError,
			)

	def _unlink_learner_records(self):
		"""Certificates and course enrollments outlive the batch that produced them."""
		for doctype in ("LMS Certificate", "LMS Certificate Request", "LMS Certificate Evaluation"):
			frappe.db.set_value(doctype, {"batch_name": self.name}, "batch_name", None)
		frappe.db.set_value(
			"LMS Enrollment", {"enrollment_from_batch": self.name}, "enrollment_from_batch", None
		)

	def autoname(self):
		if not self.name and self.title:
			self.name = generate_slug(self.title, "LMS Batch")

	def validate_added_assessments_and_courses(self):
		"""A tagged Course Creator may add only assessments they administer and
		courses they author. Checked against rows ADDED vs the stored batch, so
		existing rows survive an edit made by someone else."""
		user = frappe.session.user
		roles = frappe.get_roles(user)
		if is_site_administrator(user) or "Moderator" in roles or "Batch Evaluator" in roles:
			return
		if self.is_new():
			return

		stored_assessments = {
			(row.assessment_type, row.assessment_name)
			for row in frappe.get_all(
				"LMS Assessment",
				filters={"parent": self.name},
				fields=["assessment_type", "assessment_name"],
			)
		}
		added_assessments = [
			row
			for row in self.assessment
			if (row.assessment_type, row.assessment_name) not in stored_assessments
		]
		self._validate_added_assessments(added_assessments, user)

		stored_courses = set(frappe.get_all("Batch Course", filters={"parent": self.name}, pluck="course"))
		added_courses = {row.course for row in self.courses if row.course not in stored_courses}
		self._validate_added_courses(added_courses, user)

	def _validate_added_assessments(self, added_assessments, user):
		if not added_assessments:
			return

		by_type = {}
		for row in added_assessments:
			by_type.setdefault(row.assessment_type, set()).add(row.assessment_name)

		for assessment_type, names in by_type.items():
			# One query per assessment type in this batch, not one per row.
			administrable = set(frappe.db.sql_list(administrable_assessment_names(assessment_type, user)))
			unauthorised = names - administrable
			if unauthorised:
				frappe.throw(
					_("You are not authorized to add {0} to this batch.").format(next(iter(unauthorised))),
					frappe.PermissionError,
				)

	def _validate_added_courses(self, added_courses, user):
		if not added_courses:
			return

		authored = courses_authored_by(user, added_courses)
		unauthorised = added_courses - authored
		if unauthorised:
			title = frappe.db.get_value("LMS Course", next(iter(unauthorised)), "title")
			frappe.throw(
				_("You are not authorized to add {0} to this batch.").format(frappe.bold(title)),
				frappe.PermissionError,
			)

	def validate_batch_end_date(self):
		if getdate(self.end_date) < getdate(self.start_date):
			frappe.throw(_("Batch end date cannot be before the batch start date"))

	def validate_batch_time(self):
		if self.start_time and self.end_time:
			if get_time(self.start_time) >= get_time(self.end_time):
				frappe.throw(_("Batch start time cannot be greater than or equal to end time."))

	def validate_duplicate_courses(self):
		courses = [row.course for row in self.courses]
		duplicates = {course for course in courses if courses.count(course) > 1}
		if len(duplicates):
			title = frappe.db.get_value("LMS Course", next(iter(duplicates)), "title")
			frappe.throw(_("Course {0} has already been added to this batch.").format(frappe.bold(title)))

	def validate_payments_app(self):
		if self.paid_batch:
			installed_apps = frappe.get_installed_apps()
			if "payments" not in installed_apps:
				documentation_link = "https://docs.frappe.io/learning/setting-up-payment-gateway"
				frappe.throw(
					_(
						"Please install the Payments App to create a paid batch. Refer to the documentation for more details. {0}"
					).format(documentation_link)
				)

	def validate_amount_and_currency(self):
		if self.paid_batch and (not self.amount or not self.currency):
			frappe.throw(_("Amount and currency are required for paid batches."))

	def validate_duplicate_assessments(self):
		assessments = [row.assessment_name for row in self.assessment]
		for assessment in self.assessment:
			if assessments.count(assessment.assessment_name) > 1:
				title = frappe.db.get_value(assessment.assessment_type, assessment.assessment_name, "title")
				frappe.throw(
					_("Assessment {0} has already been added to this batch.").format(frappe.bold(title))
				)

	def validate_evaluation_end_date(self):
		if self.evaluation_end_date and getdate(self.evaluation_end_date) < getdate(self.end_date):
			frappe.throw(_("Evaluation end date cannot be less than the batch end date."))

	def validate_late_enrollment(self):
		if not self.allow_late_enrollment:
			self.last_enrollment_date = None
			return
		if not self.last_enrollment_date:
			frappe.throw(_("Set the last enrolment date to allow enrolment after the batch starts."))
		last = getdate(self.last_enrollment_date)
		if last < getdate(self.start_date) or last > getdate(self.end_date):
			frappe.throw(_("The last enrolment date must fall between the batch's start and end dates."))

	def validate_seats_left(self):
		if cint(self.seat_count) < 0:
			frappe.throw(_("Seat count cannot be negative."))

		students = frappe.db.count("LMS Batch Enrollment", batch_learners(self.name))
		if cint(self.seat_count) and cint(self.seat_count) < students:
			frappe.throw(_("There are no seats available in this batch."))

	def validate_timetable(self):
		for schedule in self.timetable:
			if schedule.start_time and schedule.end_time:
				if get_time(schedule.start_time) > get_time(schedule.end_time) or get_time(
					schedule.start_time
				) == get_time(schedule.end_time):
					frappe.throw(
						_("Row #{0} Start time cannot be greater than or equal to end time.").format(
							schedule.idx
						)
					)

				if get_time(schedule.start_time) < get_time(self.start_time) or get_time(
					schedule.start_time
				) > get_time(self.end_time):
					frappe.throw(
						_("Row #{0} Start time cannot be outside the batch duration.").format(schedule.idx)
					)

				if get_time(schedule.end_time) < get_time(self.start_time) or get_time(
					schedule.end_time
				) > get_time(self.end_time):
					frappe.throw(
						_("Row #{0} End time cannot be outside the batch duration.").format(schedule.idx)
					)

			if not schedule.date:
				frappe.throw(_("Row #{0} Date is required.").format(schedule.idx))

			date = getdate(schedule.date)
			if date < getdate(self.start_date) or date > getdate(self.end_date):
				frappe.throw(_("Row #{0} Date cannot be outside the batch duration.").format(schedule.idx))

	def on_payment_authorized(self, payment_status):
		if payment_status in ["Authorized", "Completed"]:
			update_payment_record("LMS Batch", self.name)


def send_notification_for_published_batch(batch):
	send_notification = frappe.db.get_single_value("LMS Settings", "send_notification_for_published_batches")
	if not send_notification:
		return

	if not batch.published:
		return
	if batch.notification_sent:
		return

	if send_notification == "Email":
		send_email_notification_for_published_batch(batch)
	else:
		send_system_notification_for_published_batch(batch)


def send_email_notification_for_published_batch(batch):
	brand_name = frappe.db.get_single_value("Website Settings", "app_name")
	brand_logo = frappe.db.get_single_value("Website Settings", "banner_image")
	subject = _("A new course has been published on {0}").format(brand_name)
	template = "published_batch_notification"
	students = frappe.get_all(
		"User", {"enabled": 1, "name": ("not in", frappe.STANDARD_USERS)}, pluck="email"
	)
	instructors = get_instructors("LMS Batch", batch.name)

	args = {
		"brand_logo": brand_logo,
		"brand_name": brand_name,
		"title": batch.title,
		"short_introduction": batch.description,
		"start_date": batch.start_date,
		"end_date": batch.end_date,
		"start_time": batch.start_time,
		"medium": batch.medium,
		"timezone": format_timezone(batch.timezone, batch.start_date),
		"instructors": instructors,
		"batch_url": frappe.utils.get_url(get_lms_route(f"batches/{batch.name}")),
	}

	frappe.sendmail(
		recipients=get_email_addresses(instructor.name for instructor in instructors),
		bcc=students,
		subject=subject,
		template=template,
		args=args,
	)
	frappe.db.set_value("LMS Batch", batch.name, "notification_sent", 1)


def send_system_notification_for_published_batch(batch):
	students = frappe.get_all("User", {"enabled": 1}, pluck="name")
	instructors = frappe.get_all("Course Instructor", {"parent": batch.name}, pluck="instructor")
	instructor_name = frappe.db.get_value("User", instructors[0], "full_name")
	notification = frappe._dict(
		{
			"subject": _("{0} has published a new batch {1}").format(
				frappe.bold(instructor_name), frappe.bold(batch.title)
			),
			"email_content": _(
				"A new batch '{0}' has been published that might interest you. Check it out!"
			).format(batch.title),
			"document_type": "LMS Batch",
			"document_name": batch.name,
			"from_user": instructors[0] if instructors else None,
			"type": "Alert",
			"link": get_lms_route(f"batches/{batch.name}"),
		}
	)
	make_notification_logs(notification, students)
	frappe.db.set_value("LMS Batch", batch.name, "notification_sent", 1)


def get_enrollment_close_date(batch: str | dict) -> date | None:
	"""The last day, in the site's timezone, a learner can enroll: the start date, or
	the last enrolment date when late enrolment is on. `batch` is a name or a row
	carrying start_date, allow_late_enrollment and last_enrollment_date."""
	if isinstance(batch, str):
		batch = frappe.db.get_value(
			"LMS Batch", batch, ["start_date", "allow_late_enrollment", "last_enrollment_date"], as_dict=True
		)
	if not batch or not batch.get("start_date"):
		return None
	if batch.get("allow_late_enrollment") and batch.get("last_enrollment_date"):
		return getdate(batch.get("last_enrollment_date"))
	return getdate(batch.get("start_date"))


def is_enrollment_open(batch: str | dict) -> bool:
	"""Enrolment stays open through the close date, compared as site dates, the way the
	start date always has been. Seats are checked separately."""
	close_date = get_enrollment_close_date(batch)
	return bool(close_date) and getdate() <= close_date


@frappe.whitelist()
def get_batch_timetable(batch: str):
	roles = frappe.get_roles()
	is_batch_student = frappe.db.exists(
		"LMS Batch Enrollment", {"batch": batch, "member": frappe.session.user}
	)
	is_admin = "Moderator" in roles or evaluator_role_reads_batch(batch)
	if not (is_batch_student or is_admin or can_author_batch(batch)):
		frappe.throw(_("You do not have permission to see this batch's timetable."), frappe.PermissionError)

	timetable = frappe.get_all(
		"LMS Batch Timetable",
		filters={"parent": batch},
		fields=[
			"reference_doctype",
			"reference_docname",
			"date",
			"start_time",
			"end_time",
			"milestone",
			"name",
			"idx",
			"parent",
		],
		order_by="date",
	)

	timetable = get_timetable_details(timetable)
	return timetable


def get_timetable_details(timetable):
	for entry in timetable:
		entry.title = frappe.db.get_value(entry.reference_doctype, entry.reference_docname, "title")
		assessment = frappe._dict({"assessment_name": entry.reference_docname})

		if entry.reference_doctype == "Course Lesson":
			course = frappe.db.get_value(entry.reference_doctype, entry.reference_docname, "course")
			entry.url = get_lesson_url(course, get_lesson_index(entry.reference_docname))

			entry.completed = (
				True
				if frappe.db.exists(
					"LMS Course Progress",
					{
						"lesson": entry.reference_docname,
						"member": frappe.session.user,
						"status": "Complete",
					},
				)
				else False
			)

		elif entry.reference_doctype == "LMS Quiz":
			entry.url = "/quizzes"
			details = get_quiz_details(assessment, frappe.session.user)
			entry.update(details)

		elif entry.reference_doctype == "LMS Assignment":
			details = get_assignment_details(assessment, frappe.session.user)
			entry.update(details)

	timetable = sorted(timetable, key=lambda k: k["date"])
	return timetable


def send_batch_start_reminder():
	batches = frappe.get_all(
		"LMS Batch",
		{"start_date": add_days(nowdate(), 1), "published": 1},
		[
			"name",
			"title",
			"start_date",
			"start_time",
			"medium",
			"evaluation",
			"evaluation_end_date",
		],
	)

	for batch in batches:
		students = frappe.get_all(
			"LMS Batch Enrollment", filters=batch_learners(batch.name), fields=["member", "member_name"]
		)
		for student in students:
			send_mail(batch, student)


def send_mail(batch, student):
	subject = _("Your batch {0} is starting tomorrow").format(batch.title)
	template = "batch_start_reminder"

	args = {
		"student_name": student.member_name,
		"title": batch.title,
		"start_date": batch.start_date,
		"start_time": batch.start_time,
		"medium": batch.medium,
		"name": batch.name,
		"evaluation": batch.evaluation,
		"evaluation_end_date": batch.evaluation_end_date,
	}

	frappe.sendmail(
		recipients=get_email_address(student.member),
		subject=subject,
		template=template,
		args=args,
		header=[_(f"Batch Start Reminder: {batch.title}"), "orange"],
	)


def has_permission(doc, ptype="read", user=None):
	user = user or frappe.session.user
	if user == "Guest" and not guest_access_allowed():
		return False

	roles = frappe.get_roles(user)
	if "Moderator" in roles:
		return True

	if ptype not in ("read", "select", "print"):
		# A new batch has no People yet; creation stays governed by the DocPerm grant.
		# Graders read the batch; only editors change it.
		if doc.is_new():
			return True
		if ptype == "delete":
			return owns("LMS Batch", doc.name, user=user)
		return can_instruct_batch(doc.name, user=user)

	if can_author_batch(doc.name, user=user):
		return True

	is_enrolled = frappe.db.exists("LMS Batch Enrollment", {"batch": doc.name, "member": user})
	if is_enrolled:
		return True

	is_batch_published = frappe.db.get_value("LMS Batch", doc.name, "published")
	if is_batch_published:
		return True

	return False


def get_permission_query_conditions(user=None):
	"""List-read counterpart of has_permission above: published, enrolled, or authored."""
	user = user or frappe.session.user
	if is_site_administrator(user):
		return ""

	if user == "Guest" and not guest_access_allowed():
		return "1 = 0"

	roles = frappe.get_roles(user)
	if "Moderator" in roles:
		return ""

	batch = frappe.qb.DocType("LMS Batch")
	enrollment = frappe.qb.DocType("LMS Batch Enrollment")
	member = LiteralValue(frappe.db.escape(user))
	enrolled = frappe.qb.from_(enrollment).select(enrollment.batch).where(enrollment.member == member)
	condition = Bracket(
		(batch.published == 1) | batch.name.isin(enrolled) | authored_batch_condition(batch.name, user)
	)
	return condition.get_sql(with_namespace=True, quote_char="`" if frappe.db.db_type == "mariadb" else '"')

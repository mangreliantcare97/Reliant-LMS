"""Create one test account per role, with a known password, for hands-on testing.

Run on a site with: bench --site <site> execute qa_test_users.run
Run it again safely: an account that exists is updated, not duplicated.
"""

import frappe

PASSWORD = "Reliant#2026"

ACCOUNTS = (
	("admin@reliant.test", "Ada", "Admin", ["System Manager", "Moderator", "Course Creator"], "System User"),
	("moderator@reliant.test", "Mo", "Moderator", ["Moderator", "Course Creator"], "Website User"),
	("creator@reliant.test", "Cleo", "Creator", ["Course Creator"], "Website User"),
	("evaluator@reliant.test", "Evan", "Evaluator", ["Batch Evaluator"], "Website User"),
	("learner@reliant.test", "Lee", "Learner", ["LMS Student"], "Website User"),
)


def _user(email, first, last, roles, user_type):
	if frappe.db.exists("User", email):
		user = frappe.get_doc("User", email)
	else:
		user = frappe.get_doc(
			{
				"doctype": "User",
				"email": email,
				"first_name": first,
				"last_name": last,
				"user_type": user_type,
				"send_welcome_email": 0,
			}
		)
	user.first_name, user.last_name, user.user_type = first, last, user_type
	user.enabled = 1
	user.set("roles", [{"role": role} for role in roles])
	user.save(ignore_permissions=True)
	user.new_password = PASSWORD
	user.save(ignore_permissions=True)
	return user.name


def _course():
	published = frappe.get_all(
		"LMS Course", filters={"published": 1}, pluck="name", order_by="creation asc", limit=1
	)
	if published:
		return published[0]
	return frappe.get_all("LMS Course", pluck="name", order_by="creation asc", limit=1)[0]


def run():
	users = {email: _user(email, *rest) for email, *rest in ACCOUNTS}
	learner = users["learner@reliant.test"]
	creator = users["creator@reliant.test"]
	evaluator = users["evaluator@reliant.test"]

	course = _course()
	if not frappe.db.exists("Course Instructor", {"parent": course, "instructor": creator}):
		doc = frappe.get_doc("LMS Course", course)
		doc.append("instructors", {"instructor": creator})
		doc.save(ignore_permissions=True)

	if not frappe.db.exists("LMS Enrollment", {"course": course, "member": learner}):
		frappe.get_doc({"doctype": "LMS Enrollment", "course": course, "member": learner}).insert(
			ignore_permissions=True
		)

	batch = frappe.get_all(
		"LMS Batch",
		filters={"published": 1},
		pluck="name",
		order_by="creation asc",
		limit=1,
	)
	batch = batch[0] if batch else None
	if batch:
		if not frappe.db.exists("LMS Batch Enrollment", {"batch": batch, "member": learner}):
			frappe.get_doc(
				{"doctype": "LMS Batch Enrollment", "batch": batch, "member": learner}
			).insert(ignore_permissions=True)
		from lms.lms.people import GRADER, add_missing_rows

		add_missing_rows("LMS Batch", batch, [(evaluator, GRADER)])

	frappe.db.commit()
	return {
		"course": course,
		"batch": batch,
		"accounts": {email: PASSWORD for email in users},
	}

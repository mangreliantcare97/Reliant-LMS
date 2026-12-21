"""Remove every training course from lms-qa and its dependent records.

Run inside the lms-qa frappe container:
  bench --site lms.localhost console < /tmp/delete_courses.py

Only course-related records are touched. Users, settings, categories,
non-course batches and unrelated files are left alone.
"""
import json

import frappe
from lms.lms.api import delete_course

courses = frappe.get_all("LMS Course", pluck="name", order_by="name")
report = {"courses": courses, "deleted": {}}

quizzes = frappe.get_all("LMS Quiz", filters={"course": ("in", courses)}, pluck="name")
questions = set()
for quiz in quizzes:
    for row in frappe.get_doc("LMS Quiz", quiz).questions:
        questions.add(row.question)
assignments = frappe.get_all("LMS Assignment", filters={"course": ("in", courses)}, pluck="name")
batches = frappe.get_all(
    "Batch Course", filters={"course": ("in", courses), "parenttype": "LMS Batch"}, pluck="parent"
)
batches = sorted(set(batches))
files = frappe.get_all(
    "File",
    filters={"attached_to_doctype": "LMS Course", "attached_to_name": ("in", courses)},
    pluck="name",
)
submissions = frappe.get_all("LMS Quiz Submission", filters={"quiz": ("in", quizzes)}, pluck="name")

report["to_remove"] = {
    "quizzes": quizzes,
    "questions": sorted(questions),
    "assignments": assignments,
    "batches": batches,
    "files": files,
    "quiz_submissions": submissions,
}

for course in courses:
    if frappe.db.exists("LMS Course", course):
        delete_course(course)
        report["deleted"].setdefault("courses", []).append(course)

for name in submissions:
    if frappe.db.exists("LMS Quiz Submission", name):
        frappe.delete_doc("LMS Quiz Submission", name, ignore_permissions=True)
        report["deleted"].setdefault("quiz_submissions", []).append(name)

for quiz in quizzes:
    if frappe.db.exists("LMS Quiz", quiz):
        frappe.delete_doc("LMS Quiz", quiz, ignore_permissions=True)
        report["deleted"].setdefault("quizzes", []).append(quiz)

for question in sorted(questions):
    if not frappe.db.exists("LMS Question", question):
        continue
    still_used = frappe.db.exists("LMS Quiz Question", {"question": question})
    if not still_used:
        frappe.delete_doc("LMS Question", question, ignore_permissions=True)
        report["deleted"].setdefault("questions", []).append(question)

for assignment in assignments:
    if not frappe.db.exists("LMS Assignment", assignment):
        continue
    for sub in frappe.get_all("LMS Assignment Submission", filters={"assignment": assignment}, pluck="name"):
        frappe.delete_doc("LMS Assignment Submission", sub, ignore_permissions=True)
    frappe.delete_doc("LMS Assignment", assignment, ignore_permissions=True)
    report["deleted"].setdefault("assignments", []).append(assignment)

for batch in batches:
    if frappe.db.exists("LMS Batch", batch):
        frappe.delete_doc("LMS Batch", batch, ignore_permissions=True)
        report["deleted"].setdefault("batches", []).append(batch)

for file in files:
    if frappe.db.exists("File", file):
        frappe.delete_doc("File", file, ignore_permissions=True)
        report["deleted"].setdefault("files", []).append(file)

frappe.db.commit()

print("DELETE_REPORT=" + json.dumps(report, indent=2))
with open("/tmp/delete_report.json", "w") as f:
    json.dump(report, f, indent=2)

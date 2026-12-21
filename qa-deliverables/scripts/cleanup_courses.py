import json

import frappe
from lms.lms.api import delete_course

done = {"quizzes": [], "questions": [], "courses": [], "assignments": []}

for quiz in frappe.get_all("LMS Quiz", pluck="name", order_by="name"):
    qnames = frappe.get_all(
        "LMS Quiz Question", filters={"parent": quiz, "parenttype": "LMS Quiz"}, pluck="question"
    )
    frappe.delete_doc("LMS Quiz", quiz, ignore_permissions=True)
    done["quizzes"].append(quiz)
    for q in set(qnames):
        if frappe.db.exists("LMS Question", q) and not frappe.db.exists("LMS Quiz Question", {"question": q}):
            frappe.delete_doc("LMS Question", q, ignore_permissions=True)
            done["questions"].append(q)

for course in frappe.get_all("LMS Course", pluck="name", order_by="name"):
    delete_course(course)
    done["courses"].append(course)

for assignment in frappe.get_all("LMS Assignment", pluck="name", order_by="name"):
    for sub in frappe.get_all("LMS Assignment Submission", filters={"assignment": assignment}, pluck="name"):
        frappe.delete_doc("LMS Assignment Submission", sub, ignore_permissions=True)
    frappe.delete_doc("LMS Assignment", assignment, ignore_permissions=True)
    done["assignments"].append(assignment)

frappe.db.commit()
print("CLEANUP_DONE=" + json.dumps(done))

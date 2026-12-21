import json

import frappe

courses = frappe.get_all(
    "LMS Course",
    fields=["name", "title", "published", "status", "category", "estimated_minutes", "published_on", "creation", "enable_certification", "short_introduction"],
    order_by="name asc",
)
out = []
for c in courses:
    refs = frappe.get_all("Chapter Reference", filters={"parent": c.name, "parenttype": "LMS Course"}, fields=["chapter", "idx"], order_by="idx asc")
    chapters = [frappe.db.get_value("Course Chapter", r.chapter, "title") for r in refs]
    lessons = frappe.get_all("Course Lesson", filters={"course": c.name}, fields=["name", "title", "chapter", "content"], order_by="creation asc")
    reading = check_lessons = final_lessons = refs_lessons = checklist_lessons = 0
    for les in lessons:
        t = (les.title or "").lower()
        if t.startswith("knowledge check:"):
            check_lessons += 1
        elif "references, review" in t:
            refs_lessons += 1
        elif t.startswith("final assessment") or "final assessment" in t or t.startswith("final quiz"):
            final_lessons += 1
        else:
            reading += 1
        if "checklist" in t or "observation" in t or "walkthrough" in t:
            checklist_lessons += 1
    quizzes = frappe.get_all(
        "LMS Quiz",
        filters={"course": c.name},
        fields=["name", "title", "passing_percentage", "max_attempts", "shuffle_questions", "total_marks", "show_answers", "show_submission_history"],
        order_by="name asc",
    )
    qinfo = []
    for q in quizzes:
        qcount = frappe.db.count("LMS Quiz Question", {"parent": q.name, "parenttype": "LMS Quiz"})
        qinfo.append({
            "name": q.name,
            "title": q.title,
            "kind": "final" if q.name.endswith("-final") else "knowledge_check",
            "questions": qcount,
            "passing_percentage": q.passing_percentage,
            "max_attempts": q.max_attempts,
            "shuffle_questions": int(q.shuffle_questions or 0),
            "show_answers": int(q.show_answers or 0),
            "show_submission_history": int(q.show_submission_history or 0),
        })
    out.append({
        "slug": c.name,
        "title": c.title,
        "status": c.status,
        "published": int(c.published or 0),
        "enable_certification": int(c.enable_certification or 0),
        "category": c.category,
        "estimated_minutes": c.estimated_minutes,
        "published_on": str(c.published_on or ""),
        "creation": str(c.creation),
        "url": f"http://lms.localhost:8000/lms/courses/{c.name}",
        "chapters": chapters,
        "chapter_count": len(chapters),
        "lesson_count": len(lessons),
        "reading_lessons": reading,
        "check_lessons": check_lessons,
        "reference_lessons": refs_lessons,
        "final_lessons": final_lessons,
        "checklist_lessons": checklist_lessons,
        "quiz_count": len(qinfo),
        "knowledge_check_count": sum(1 for q in qinfo if q["kind"] == "knowledge_check"),
        "final_count": sum(1 for q in qinfo if q["kind"] == "final"),
        "check_questions": sum(q["questions"] for q in qinfo if q["kind"] == "knowledge_check"),
        "final_questions": sum(q["questions"] for q in qinfo if q["kind"] == "final"),
        "total_quiz_questions": sum(q["questions"] for q in qinfo),
        "passing_percentages": sorted(set(q["passing_percentage"] for q in qinfo)),
        "max_attempts_values": sorted(set(q["max_attempts"] for q in qinfo)),
        "shuffle_all": all(q["shuffle_questions"] == 1 for q in qinfo),
        "quizzes": qinfo,
    })

totals = {
    "courses": len(out),
    "published": sum(1 for c in out if c["published"]),
    "chapters": sum(c["chapter_count"] for c in out),
    "lessons": sum(c["lesson_count"] for c in out),
    "reading_lessons": sum(c["reading_lessons"] for c in out),
    "check_lessons": sum(c["check_lessons"] for c in out),
    "reference_lessons": sum(c["reference_lessons"] for c in out),
    "final_lessons": sum(c["final_lessons"] for c in out),
    "checklist_lessons": sum(c["checklist_lessons"] for c in out),
    "quizzes": sum(c["quiz_count"] for c in out),
    "check_quizzes": sum(c["knowledge_check_count"] for c in out),
    "final_quizzes": sum(c["final_count"] for c in out),
    "quiz_questions": sum(c["total_quiz_questions"] for c in out),
    "check_questions": sum(c["check_questions"] for c in out),
    "final_questions": sum(c["final_questions"] for c in out),
    "lms_quiz_question_rows": frappe.db.count("LMS Quiz Question"),
    "lms_lesson_assessments": frappe.db.count("LMS Lesson Assessment"),
    "enrollments_total": frappe.db.count("LMS Enrollment", {"course": ["in", [c["slug"] for c in out]]}),
    "certificates_total": frappe.db.count("LMS Certificate", {"course": ["in", [c["slug"] for c in out]]}),
    "quiz_submissions_total": frappe.db.count("LMS Quiz Submission"),
    "course_progress_total": frappe.db.count("LMS Course Progress"),
}
qa_users = []
for email in ["qa.course.tester@example.com", "qa.course.unenrolled@example.com"]:
    u = frappe.db.get_value("User", {"email": email}, ["name", "email", "enabled"], as_dict=True)
    if u:
        qa_users.append({"id": u.name, "email": u.email, "enabled": int(u.enabled), "roles": [r.role for r in frappe.get_all("Has Role", filters={"parent": u.name, "parenttype": "User"}, fields=["role"])]})

with open("/tmp/final_inventory.json", "w") as f:
    json.dump({"totals": totals, "courses": out, "qa_users": qa_users}, f, indent=2)
print("FINAL_TOTALS", json.dumps(totals))
print("FINAL_QA_USERS", len(qa_users))
for u in qa_users:
    print("QA_USER", u)

"""Non-administrator learner validation for all lms-qa courses.

Creates/reuses QA learner accounts (LMS Student), enrols one, navigates every
lesson, submits quizzes, checks scoring, pass mark, attempts, completion and
certificate state. Run inside the lms-qa container via the Frappe console.
"""
import glob
import importlib.util
import json
import os

import frappe

from lms.lms.doctype.course_lesson.course_lesson import save_progress
from lms.lms.doctype.lms_quiz.lms_quiz import submit_quiz
from lms.lms.utils import get_course_outline, get_course_progress, get_lesson

EMAIL = "qa.course.tester@example.com"
UNENROLLED_EMAIL = "qa.course.unenrolled@example.com"
PASSWORD = "Qa!2026Learner#Lms"
ADMIN = frappe.session.user
MEMBER = None
results = {"errors": [], "warnings": [], "courses": [], "checks": {}}


def error(scope, msg):
    results["errors"].append(f"{scope}: {msg}")
    print("TEST_ERR", scope, msg)


def load_content():
    out = []
    for p in sorted(glob.glob("/tmp/content/batch_*.py")):
        spec = importlib.util.spec_from_file_location(os.path.basename(p)[:-3], p)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        out.extend(m.COURSES)
    return out


def ensure_user(email, first, last):
    name = frappe.db.get_value("User", {"email": email}, "name")
    if not name:
        u = frappe.get_doc({
            "doctype": "User",
            "email": email,
            "first_name": first,
            "last_name": last,
            "enabled": 1,
            "user_type": "System User",
            "send_welcome_email": 0,
            "new_password": PASSWORD,
            "roles": [{"role": "LMS Student"}],
        })
        u.insert(ignore_permissions=True)
        frappe.db.commit()
        name = frappe.db.get_value("User", {"email": email}, "name")
    return name


def correct_answers(quiz):
    rows = frappe.get_all("LMS Quiz Question", filters={"parent": quiz, "parenttype": "LMS Quiz"}, fields=["question"], order_by="idx asc")
    out = []
    for r in rows:
        q = frappe.get_doc("LMS Question", r.question)
        opts = [getattr(q, f"option_{i}") for i in range(1, 11) if getattr(q, f"option_{i}")]
        correct = [getattr(q, f"option_{i}") for i in range(1, 11) if getattr(q, f"is_correct_{i}")]
        out.append({"question_name": q.name, "answer": correct, "wrong": [next(o for o in opts if o not in correct)]})
    return out


def submit(quiz, answers_key="answer"):
    ans = correct_answers(quiz)
    payload = [{"question_name": a["question_name"], "answer": a[answers_key]} for a in ans]
    return submit_quiz(quiz=quiz, results=json.dumps(payload))


def quiz_for_lesson(lesson_name):
    content = frappe.db.get_value("Course Lesson", lesson_name, "content")
    data = json.loads(content or "{}")
    for b in data.get("blocks", []):
        if b.get("type") == "quiz":
            return (b.get("data") or {}).get("quiz")
    return None


def main():
    global MEMBER
    content = load_content()
    MEMBER = ensure_user(EMAIL, "QA", "Course Tester")
    frappe.set_user(MEMBER)

    # 1) Access/enrolment, navigation, final quiz pass per course.
    for c in content:
        slug = c["slug"]
        row = {"slug": slug, "enrolled": False, "outline_chapters": 0, "outline_lessons": 0,
               "lessons_accessible": 0, "lessons_expected": 0, "final_score": None, "final_percent": None,
               "final_pass": None, "final_lesson_completed": False, "enrolment_progress": None}
        try:
            if not frappe.db.exists("LMS Enrollment", {"course": slug, "member": MEMBER}):
                enr = frappe.get_doc({"doctype": "LMS Enrollment", "course": slug, "member": MEMBER})
                enr.insert()
                frappe.db.commit()
            row["enrolled"] = bool(frappe.db.exists("LMS Enrollment", {"course": slug, "member": MEMBER}))

            outline = get_course_outline(slug, progress=True)
            row["outline_chapters"] = len(outline)
            row["outline_lessons"] = sum(len(ch.get("lessons", [])) for ch in outline)
            row["lessons_expected"] = sum(1 for l in frappe.get_all("Course Lesson", filters={"course": slug}, fields=["name"]))
            if len(outline) != 3:
                error(slug, f"non-admin outline has {len(outline)} chapters")
            if row["outline_lessons"] != row["lessons_expected"]:
                error(slug, f"outline lessons {row['outline_lessons']} != {row['lessons_expected']}")

            for ci, chapter in enumerate(outline, start=1):
                lessons = chapter.get("lessons", [])
                for li, lesson_row in enumerate(lessons, start=1):
                    lesson_name = lesson_row.get("name")
                    data = get_lesson(slug, ci, li)
                    if not data or data.get("locked"):
                        error(slug, f"lesson nav {ci}-{li} ({lesson_name}) returned locked/empty")
                    else:
                        row["lessons_accessible"] += 1
                        p = data.get("content") or ""
                        if not p:
                            error(slug, f"lesson nav {ci}-{li} has no content in API payload")
                        if data.get("title") != lesson_row.get("title"):
                            error(slug, f"lesson nav {ci}-{li} title mismatch")
            if row["lessons_accessible"] != row["lessons_expected"]:
                error(slug, f"accessible lessons {row['lessons_accessible']} != {row['lessons_expected']}")

            final_quiz = f"{slug}-final"
            if slug == "care-induction":
                fail_res = submit(f"{slug}-m1-check", "wrong")
                results["checks"]["fail_scoring"] = fail_res
                if fail_res.get("pass") is not False or fail_res.get("percentage") != 0:
                    error(slug, f"wrong answers did not fail: {fail_res}")
                frappe.db.commit()
                check_res = submit(f"{slug}-m1-check", "answer")
                if not check_res.get("pass") or check_res.get("percentage") != 100:
                    error(slug, f"correct answers did not pass check: {check_res}")
                frappe.db.commit()

            fres = submit(final_quiz)
            frappe.db.commit()
            row["final_score"] = fres.get("score")
            row["final_percent"] = fres.get("percentage")
            row["final_pass"] = fres.get("pass")
            if not fres.get("pass") or fres.get("percentage") != 100 or fres.get("score") != 10:
                error(slug, f"final correct answers result unexpected: {fres}")
            final_lesson = frappe.db.get_value("LMS Quiz", final_quiz, "lesson")
            row["final_lesson_completed"] = bool(frappe.db.exists("LMS Course Progress", {"lesson": final_lesson, "member": MEMBER, "status": "Complete"}))
            if not row["final_lesson_completed"]:
                error(slug, "final quiz lesson not completed after pass")

            prog = get_course_progress(slug, MEMBER)
            row["enrolment_progress"] = prog
        except Exception as e:
            error(slug, f"exception: {type(e).__name__}: {e}")
            try:
                frappe.db.rollback()
            except Exception:
                pass
        results["courses"].append(row)
        print("COURSE_DONE", slug, row["enrolled"], row["lessons_accessible"], row["final_percent"])

    # 2) Full completion for care-induction as the learner.
    try:
        slug = "care-induction"
        outline = get_course_outline(slug, progress=True)
        lesson_names = []
        for ci, chapter in enumerate(outline, start=1):
            for li, lesson_row in enumerate(chapter.get("lessons", []), start=1):
                ch_name = frappe.db.get_value("Chapter Reference", {"parent": slug, "idx": ci}, "chapter")
                lname = frappe.db.get_value("Lesson Reference", {"parent": ch_name, "idx": li}, "lesson")
                lesson_names.append(lname)
                q = quiz_for_lesson(lname)
                if q:
                    if q != f"{slug}-m1-check":
                        res = submit(q)
                        if not res.get("pass"):
                            error(slug, f"full completion quiz {q} did not pass: {res}")
                        frappe.db.commit()
                else:
                    save_progress(lname, slug)
                    frappe.db.commit()
        results["checks"]["care_induction_lesson_names"] = lesson_names
        prog = get_course_progress(slug, MEMBER)
        results["checks"]["care_induction_completion_progress"] = prog
        enr_progress = frappe.db.get_value("LMS Enrollment", {"course": slug, "member": MEMBER}, "progress")
        results["checks"]["care_induction_enrolment_progress"] = enr_progress
        if (prog or 0) < 100 or (enr_progress or 0) < 100:
            error(slug, f"full completion progress is not 100 (course={prog}, enrolment={enr_progress})")
        cert_count = frappe.db.count("LMS Certificate", {"course": slug, "member": MEMBER})
        results["checks"]["certificates_for_test_user"] = cert_count
        if cert_count:
            error(slug, "certificate unexpectedly issued")
        results["checks"]["care_induction_completed_lessons"] = frappe.db.count("LMS Course Progress", {"course": slug, "member": MEMBER, "status": "Complete"})
    except Exception as e:
        error("completion", f"exception: {type(e).__name__}: {e}")
        frappe.db.rollback()

    # 3) Attempt limit: 3 wrong attempts allowed, 4th refused, on lone-working m1 check.
    try:
        quiz = "lone-working-m1-check"
        before = frappe.db.count("LMS Quiz Submission", {"quiz": quiz, "member": MEMBER})
        for i in range(3):
            r = submit(quiz, "wrong")
            if r.get("pass") is not False:
                error("attempts", f"wrong attempt {i+1} passed")
            frappe.db.commit()
        fourth_error = None
        try:
            submit(quiz, "wrong")
            frappe.db.commit()
        except Exception as e:
            fourth_error = type(e).__name__ + ": " + str(e)
            frappe.db.rollback()
        after = frappe.db.count("LMS Quiz Submission", {"quiz": quiz, "member": MEMBER})
        results["checks"]["attempt_limit"] = {"before": before, "after_3": before + 3, "after_4": after, "fourth_error": fourth_error}
        if not fourth_error:
            error("attempts", "4th attempt was not refused")
        if after != before + 3:
            error("attempts", f"expected {before+3} submissions, found {after}")
    except Exception as e:
        error("attempts", f"exception: {type(e).__name__}: {e}")
        frappe.db.rollback()

    # 4) Non-enrolled published course access check with a fresh LMS Student.
    try:
        frappe.set_user(ADMIN)
        guest_member = ensure_user(UNENROLLED_EMAIL, "QA", "Unenrolled")
        frappe.set_user(guest_member)
        quiz = "care-induction-final"
        denied = None
        try:
            submit(quiz)
            frappe.db.commit()
        except Exception as e:
            denied = type(e).__name__ + ": " + str(e)
            frappe.db.rollback()
        results["checks"]["unenrolled_quiz_submit_denied"] = denied
        if not denied:
            error("access", "unenrolled student was able to submit a quiz")
        results["checks"]["unenrolled_member"] = guest_member
    except Exception as e:
        error("access", f"exception: {type(e).__name__}: {e}")
        frappe.db.rollback()
    finally:
        frappe.set_user(ADMIN)

    results["member"] = MEMBER
    with open("/tmp/learner_results.json", "w") as f:
        json.dump(results, f, indent=2)
    print("LEARNER_ERRORS", len(results["errors"]))
    print("LEARNER_DONE", len(results["courses"]))


main()

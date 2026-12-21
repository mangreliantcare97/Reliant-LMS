"""Validate built lms-qa courses against the content packages and LMS data."""
import glob
import importlib.util
import json
import os

import frappe

CONTENT_DIR = "/tmp/content"


def load(path, name=None):
    spec = importlib.util.spec_from_file_location(name or os.path.basename(path)[:-3], path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


sources = load(os.path.join(CONTENT_DIR, "sources.py"), "sources").SOURCES
expected = []
for p in sorted(glob.glob(os.path.join(CONTENT_DIR, "batch_*.py"))):
    expected.extend(load(p).COURSES)

errors = []
warnings = []
report = []


def err(slug, msg):
    errors.append(f"{slug}: {msg}")


if len(expected) != 30:
    errors.append(f"Expected 30 content packages, found {len(expected)}")

for c in expected:
    slug = c["slug"]
    row = {"slug": slug, "title": c["title"], "lessons": 0, "check_quizzes": 0, "final_quizzes": 0,
           "check_questions": 0, "final_questions": 0, "chapters": 0, "total_questions": 0, "questions": 0}
    if not frappe.db.exists("LMS Course", slug):
        err(slug, "course missing")
        report.append(row)
        continue
    course = frappe.get_doc("LMS Course", slug)
    row["title"] = course.title
    row["status"] = "Published" if course.published else "Draft"
    row["published"] = int(course.published or 0)
    row["url"] = f"/lms/courses/{slug}"
    if course.title != c["title"]:
        err(slug, f"title mismatch: {course.title!r}")
    if course.category != "Health & Social Care":
        err(slug, f"category is {course.category!r}")
    if course.published:
        err(slug, "course should still be a draft during validation")
    if course.enable_certification:
        err(slug, "certification must be disabled")
    desc = course.description or ""
    if c["limitations"][:40] not in desc:
        err(slug, "description missing limitations")
    if "Content review date" not in desc or "80%" not in desc:
        err(slug, "description missing review date or pass mark")
    if not course.short_introduction:
        err(slug, "missing short introduction")

    refs = frappe.get_all("Chapter Reference", filters={"parent": slug, "parenttype": "LMS Course"}, fields=["chapter", "idx"], order_by="idx asc")
    chapter_names = [r.chapter for r in refs]
    chapters = [frappe.db.get_value("Course Chapter", n, ["name", "title"], as_dict=True) for n in chapter_names]
    row["chapters"] = len(chapters)
    if len(chapters) != 3:
        err(slug, f"expected 3 chapters, found {len(chapters)}")
    elif [ch.title for ch in chapters] != [m["title"] for m in c["modules"]]:
        err(slug, "chapter titles or order do not match modules")

    lessons = frappe.get_all("Course Lesson", filters={"course": slug}, fields=["name", "title", "chapter", "content"], order_by="creation asc")
    row["lessons"] = len(lessons)
    expected_lessons = 3 * 2 + 1 + 1 + len(c.get("extra_lessons", []))
    if len(lessons) != expected_lessons:
        err(slug, f"expected {expected_lessons} lessons, found {len(lessons)}")

    quiz_lessons = 0
    check_refs = 0
    final_refs = 0
    for les in lessons:
        if not les.title:
            err(slug, f"lesson {les.name} has no title")
        content = les.content or ""
        try:
            data = json.loads(content)
        except Exception:
            err(slug, f"lesson {les.name} content is not valid JSON")
            continue
        blocks = data.get("blocks") or []
        if not blocks:
            err(slug, f"lesson {les.name} has no content blocks")
            continue
        quiz_blocks = [b for b in blocks if b.get("type") == "quiz"]
        md_text = " ".join((b.get("data") or {}).get("text", "") for b in blocks if b.get("type") == "markdown")
        min_md = 150 if les.title.startswith("Knowledge check:") else 300
        if len(md_text) < min_md:
            err(slug, f"lesson {les.name} markdown is too short ({len(md_text)})")
        if quiz_blocks:
            quiz_lessons += 1
            qname = (quiz_blocks[0].get("data") or {}).get("quiz")
            if not frappe.db.exists("LMS Quiz", qname):
                err(slug, f"lesson {les.name} references missing quiz {qname}")
            elif qname == f"{slug}-final":
                final_refs += 1
            else:
                check_refs += 1
            placements = frappe.get_all("LMS Lesson Assessment", filters={"parent": les.name, "parenttype": "Course Lesson", "assessment_name": qname})
            if not placements:
                err(slug, f"lesson {les.name} missing LMS Lesson Assessment placement for {qname}")
        else:
            if les.title == "References, review, limitations and accessibility":
                links = md_text.count("http")
                if links < len(c["sources"]):
                    err(slug, f"references lesson has {links} links, expected at least {len(c['sources'])}")
                if "18 December 2026" not in md_text:
                    err(slug, "references lesson missing review date")
            if "Workplace observation checklist" in les.title or "observation checklist" in les.title.lower():
                if "Assessor name" not in md_text or "Signature" not in md_text:
                    err(slug, f"checklist lesson {les.title} missing sign-off fields")

    row["quiz_lessons"] = quiz_lessons
    if quiz_lessons != 4:
        err(slug, f"expected 4 quiz lessons, found {quiz_lessons}")
    if check_refs != 3 or final_refs != 1:
        err(slug, f"quiz block refs check={check_refs} final={final_refs}")

    quizzes = frappe.get_all("LMS Quiz", filters={"course": slug}, fields=["name", "title", "passing_percentage", "max_attempts", "show_answers", "show_submission_history", "shuffle_questions", "total_marks", "lesson", "course"], order_by="creation asc")
    if len(quizzes) != 4:
        err(slug, f"expected 4 quizzes linked to course, found {len(quizzes)}")
    for quiz in quizzes:
        qrows = frappe.get_all("LMS Quiz Question", filters={"parent": quiz.name, "parenttype": "LMS Quiz"}, fields=["question", "marks", "question_detail", "type"], order_by="idx asc")
        is_final = quiz.name.endswith("-final")
        exp_n = len(c["final"]) if is_final else 3
        row["final_quizzes" if is_final else "check_quizzes"] += 1
        row["final_questions" if is_final else "check_questions"] += len(qrows)
        row["total_questions"] += len(qrows)
        if len(qrows) != exp_n:
            err(slug, f"quiz {quiz.name} has {len(qrows)} questions, expected {exp_n}")
        if quiz.passing_percentage != 80:
            err(slug, f"quiz {quiz.name} pass mark {quiz.passing_percentage}")
        if quiz.max_attempts != 3:
            err(slug, f"quiz {quiz.name} max attempts {quiz.max_attempts}")
        if not quiz.show_answers or not quiz.shuffle_questions:
            err(slug, f"quiz {quiz.name} show_answers/shuffle not both enabled")
        if quiz.total_marks != exp_n:
            err(slug, f"quiz {quiz.name} total marks {quiz.total_marks}, expected {exp_n}")
        if not quiz.lesson:
            err(slug, f"quiz {quiz.name} has no lesson stamp")
        if quiz.course != slug:
            err(slug, f"quiz {quiz.name} course link {quiz.course!r}")
        for qr in qrows:
            row["questions"] += 1
            if not frappe.db.exists("LMS Question", qr.question):
                err(slug, f"quiz {quiz.name} missing question {qr.question}")
                continue
            qd = frappe.get_doc("LMS Question", qr.question)
            opts = [getattr(qd, f"option_{i}") for i in range(1, 11) if getattr(qd, f"option_{i}")]
            correct_idx = [i for i in range(1, 11) if getattr(qd, f"is_correct_{i}")]
            expl = [getattr(qd, f"explanation_{i}") for i in range(1, 11) if getattr(qd, f"option_{i}")]
            if len(opts) < 2:
                err(slug, f"question {qd.name} has fewer than 2 options")
            if not correct_idx:
                err(slug, f"question {qd.name} has no correct answer")
            if qd.multiple != (1 if len(correct_idx) > 1 else 0):
                err(slug, f"question {qd.name} multiple flag mismatch")
            for i, ex in enumerate(expl, start=1):
                if not ex or not ex.strip():
                    err(slug, f"question {qd.name} option {i} missing feedback")
                else:
                    if i in correct_idx and not ex.startswith("Correct."):
                        err(slug, f"question {qd.name} correct option {i} feedback does not start 'Correct.'")
                    if i not in correct_idx and not ex.startswith("Incorrect."):
                        err(slug, f"question {qd.name} wrong option {i} feedback does not start 'Incorrect.'")
            if not qr.question_detail or not qr.type:
                err(slug, f"quiz {quiz.name} row for {qd.name} missing detail/type")
        # per-quiz type mix checks
        ftypes = {"multi": 0, "tf": 0}
        for qr in qrows:
            qd = frappe.get_doc("LMS Question", qr.question)
            o = [getattr(qd, f"option_{i}") for i in range(1, 11) if getattr(qd, f"option_{i}")]
            if qd.multiple:
                ftypes["multi"] += 1
            if o == ["True", "False"]:
                ftypes["tf"] += 1
        if is_final and ftypes["multi"] < 1:
            err(slug, "final assessment has no multiple-answer question")
        if is_final and len(qrows) != 10:
            err(slug, "final assessment is not 10 questions")
    report.append(row)

    # quiz names unique from slug convention
    for suffix in ["-m1-check", "-m2-check", "-m3-check", "-final"]:
        if not frappe.db.exists("LMS Quiz", slug + suffix):
            err(slug, f"missing quiz {slug}{suffix}")

# global duplicates
titles = frappe.get_all("LMS Course", fields=["name", "title"])
if len(titles) != 30:
    errors.append(f"Expected 30 courses in DB, found {len(titles)}")
if len({t.title for t in titles}) != len(titles):
    errors.append("Duplicate course titles found")
if len({t.name for t in titles}) != len(titles):
    errors.append("Duplicate course names found")

# totals
totals = {
    "courses": frappe.db.count("LMS Course"),
    "chapters": frappe.db.count("Course Chapter"),
    "lessons": frappe.db.count("Course Lesson"),
    "quizzes": frappe.db.count("LMS Quiz"),
    "questions": frappe.db.count("LMS Question"),
    "quiz_questions": frappe.db.count("LMS Quiz Question"),
    "placements": frappe.db.count("LMS Lesson Assessment"),
}
summary = {"errors": errors, "warnings": warnings, "totals": totals, "courses": report}
with open("/tmp/validation.json", "w") as f:
    json.dump(summary, f, indent=2)
print("VALIDATION_ERRORS", len(errors))
for e in errors[:80]:
    print("ERR", e)
print("TOTALS", totals)
print("VALIDATION_DONE")

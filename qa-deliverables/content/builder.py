"""Build courses in the lms-qa site from the content packages in this folder.

Run inside the lms-qa frappe container:
  bench --site lms.localhost console < /tmp/build_courses.py

Idempotent: an existing course with the same slug is skipped. Pass RECREATE=1
(before importing this module) to delete and rebuild a course that has no
enrollments yet.
"""
import glob
import importlib.util
import json
import os
import random
import string
import time

import frappe

from lms.lms import api

CONTENT_DIR = "/tmp/content"
RECREATE = os.environ.get("RECREATE") == "1"


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


sources_mod = load_module("sources", os.path.join(CONTENT_DIR, "sources.py"))
SOURCES = sources_mod.SOURCES

COURSES = []
for path in sorted(glob.glob(os.path.join(CONTENT_DIR, "batch_*.py"))):
    mod = load_module(os.path.basename(path)[:-3], path)
    COURSES.extend(mod.COURSES)


def block_id():
    return "".join(random.choices(string.hexdigits.lower()[:16], k=10))


def editorjs(blocks):
    return {
        "time": int(time.time() * 1000),
        "blocks": [{"id": block_id(), **b} for b in blocks],
        "version": "2.29.0",
    }


def header(text, level=2):
    return {"type": "header", "data": {"text": text, "level": level}}


def markdown(html):
    return {"type": "markdown", "data": {"text": html}}


def quiz_block(quiz_name):
    return {"type": "quiz", "data": {"quiz": quiz_name}}


def image_block(image_path):
    return {
        "type": "image",
        "data": {
            "url": image_path,
            "caption": "Photo: Unsplash",
            "withBorder": False,
            "stretched": False,
            "withBackground": False,
        },
    }


def source_list(keys):
    rows = []
    for key in keys:
        s = SOURCES[key]
        rows.append(s)
    return rows


def build_description(course):
    bits = [f"<p>{course['overview']}</p>"]
    bits.append("<p><strong>Who this course is for:</strong> " + course["audience"] + "</p>")
    bits.append("<p><strong>Prerequisites:</strong> " + course["prerequisites"] + "</p>")
    bits.append(
        f"<p><strong>Jurisdiction:</strong> {course['jurisdiction']}. "
        f"<strong>Estimated completion time:</strong> about {course['duration']} minutes. "
        f"<strong>Course type:</strong> {course['course_type']}.</p>"
    )
    bits.append("<p><strong>Learning objectives:</strong> By the end of this course, you will be able to:</p><ul>")
    for obj in course["objectives"]:
        bits.append(f"<li>{obj}</li>")
    bits.append("</ul>")
    bits.append(f"<p><strong>Important limitations:</strong> {course['limitations']}</p>")
    bits.append(
        "<p><strong>Assessment:</strong> Each module ends with a short knowledge check and the course ends "
        "with a 10-question final assessment. The pass mark is 80% and you may attempt each quiz up to "
        "three times. Passing a quiz shows that you can recall and apply the knowledge in this course. "
        "It does not prove practical competence.</p>"
    )
    bits.append(
        f"<p><strong>Content review date:</strong> {course['review_date']}. "
        "Content is a UK training resource and must be checked against current law, national guidance "
        "and your employer's local policies before use in practice.</p>"
    )
    return "".join(bits)


def build_references_lesson(course):
    rows = source_list(course["sources"])
    html = [
        "<h2>References and content review</h2>",
        f"<p><strong>Content review date:</strong> {course['review_date']}. "
        "This lesson records the authoritative sources used to write the course. The lesson text and quiz "
        "questions are original synthesis; third-party pages are linked, not copied.</p>",
        "<h3>Authoritative sources</h3><ul>",
    ]
    for s in rows:
        html.append(
            f'<li><a href="{s["url"]}">{s["title"]}</a> {s["publisher"]}, {s["date"]}. '
            f'Accessed {sources_mod.ACCESSED}. {s["licence"]}</li>'
        )
    html.append("</ul>")
    html.append(
        "<h3>Accessibility and safe practice</h3>"
        "<p>This course uses short sections, headings, descriptive link text and clear question wording. "
        "If you need information in another format, such as large print, easy read, audio or a different "
        "language, ask your employer or learning provider.</p>"
        "<p><strong>Limitations:</strong> " + course["limitations"] + "</p>"
        "<p><strong>No personal data:</strong> Every scenario in this course is fictional. Do not enter "
        "real patient, resident, service user, child, employee or safeguarding-case information into "
        "assessments, notes or discussion areas.</p>"
    )
    return "".join(html)


def make_question(spec):
    opts = spec["opts"]
    ans = spec["ans"]
    multiple = 1 if len(ans) > 1 else 0
    doc = frappe.get_doc(
        {
            "doctype": "LMS Question",
            "question": "<p>" + spec["q"] + "</p>",
            "type": "Choices",
            "multiple": multiple,
            "marks": 1,
        }
    )
    for i, opt in enumerate(opts, start=1):
        correct = (i - 1) in ans
        prefix = "Correct. " if correct else "Incorrect. "
        doc.set(f"option_{i}", opt)
        doc.set(f"is_correct_{i}", 1 if correct else 0)
        doc.set(f"explanation_{i}", prefix + spec["fb"])
    doc.insert(ignore_permissions=True)
    return doc


def make_quiz(name, title, course_name, specs):
    questions = [make_question(s) for s in specs]
    rows = [
        {
            "question": q.name,
            "marks": 1,
            "question_detail": q.question,
            "type": "Choices",
        }
        for q in questions
    ]
    quiz = frappe.get_doc(
        {
            "doctype": "LMS Quiz",
            "title": title,
            "course": course_name,
            "passing_percentage": 80,
            "max_attempts": 3,
            "show_answers": 1,
            "show_submission_history": 1,
            "shuffle_questions": 1,
            "questions": rows,
        }
    )
    quiz.insert(ignore_permissions=True)
    frappe.db.set_value("LMS Quiz", quiz.name, "course", course_name)
    if quiz.name != name:
        frappe.rename_doc("LMS Quiz", quiz.name, name, force=True)
        quiz = frappe.get_doc("LMS Quiz", name)
    return quiz


def build_course(course):
    slug = course["slug"]
    if frappe.db.exists("LMS Course", slug):
        if RECREATE:
            enrolled = frappe.db.count("LMS Enrollment", {"course": slug})
            if enrolled:
                raise Exception(f"{slug} has enrollments; refusing to recreate")
            frappe.delete_doc("LMS Course", slug, ignore_permissions=True)
        else:
            print("SKIP EXISTS", slug)
            return {"slug": slug, "status": "skipped"}

    doc = frappe.get_doc(
        {
            "doctype": "LMS Course",
            "title": course["title"],
            "short_introduction": course["short"],
            "description": build_description(course),
            "image": course.get("image"),
            "category": "Health & Social Care",
            "tags": course.get("tags", "health and social care, UK, non-accredited"),
            "estimated_minutes": course["duration"],
            "published": 0,
            "enable_certification": 0,
            "paid_course": 0,
            "paid_certificate": 0,
        }
    )
    doc.insert(ignore_permissions=True)
    if doc.name != slug:
        frappe.rename_doc("LMS Course", doc.name, slug, force=True)

    created = {"slug": slug, "chapters": [], "lessons": 0, "quizzes": []}

    for m_idx, module in enumerate(course["modules"], start=1):
        check_name = f"{slug}-m{m_idx}-check"
        check_title = f"{course['title']}: {module['title']} knowledge check"[:120]
        make_quiz(check_name, check_title, slug, module["check"])
        created["quizzes"].append({"name": check_name, "questions": len(module["check"])})

        chapter = api.upsert_chapter(module["title"], slug)
        created["chapters"].append(chapter.name)

        lesson_blocks = [header(module["lesson_title"], 2), markdown(module["body"])]
        if module.get("image"):
            lesson_blocks.append(image_block(module["image"]))
        lesson = api.create_lesson(
            chapter.name,
            module["lesson_title"],
            editorjs(lesson_blocks),
        )
        created["lessons"] += 1

        check_lesson_title = f"Knowledge check: {module['title']}"
        check_body = (
            f"<p>Answer the {len(module['check'])} questions below to check your understanding of "
            f"<strong>{module['title']}</strong>. You need 80% to pass. You can try up to three times.</p>"
            "<p>This check tests knowledge only. It does not assess practical competence.</p>"
        )
        api.create_lesson(
            chapter.name,
            check_lesson_title,
            editorjs([header(check_lesson_title, 2), markdown(check_body), quiz_block(check_name)]),
        )
        created["lessons"] += 1

    final_name = f"{slug}-final"
    final_title = f"{course['title']}: final assessment"[:120]
    make_quiz(final_name, final_title, slug, course["final"])
    created["quizzes"].append({"name": final_name, "questions": len(course["final"])})

    last_chapter = created["chapters"][-1]
    for extra in course.get("extra_lessons", []):
        api.create_lesson(
            last_chapter,
            extra["title"],
            editorjs([header(extra["title"], 2), markdown(extra["body"])]),
        )
        created["lessons"] += 1

    ref_title = "References, review, limitations and accessibility"
    api.create_lesson(
        last_chapter,
        ref_title,
        editorjs([header(ref_title, 2), markdown(build_references_lesson(course))]),
    )
    created["lessons"] += 1

    final_lesson_title = "Final assessment: " + course["title"]
    final_body = (
        f"<p>This final assessment has 10 questions. The pass mark is 80% and you have up to three attempts.</p>"
        "<p><strong>Passing this quiz shows knowledge only.</strong> It does not establish practical competency, "
        "a qualification, accreditation, medication competence or fitness to practice. "
        + course["limitations"]
        + "</p>"
    )
    api.create_lesson(
        last_chapter,
        final_lesson_title,
        editorjs([header(final_lesson_title, 2), markdown(final_body), quiz_block(final_name)]),
    )
    created["lessons"] += 1

    frappe.db.commit()
    print("BUILT", slug, "lessons", created["lessons"], "quizzes", len(created["quizzes"]))
    return created


results = []
for c in COURSES:
    try:
        results.append(build_course(c))
    except Exception:
        frappe.db.rollback()
        frappe.log_error(title="QA course build failed", message=frappe.get_traceback())
        print("FAILED", c.get("slug"))
        print(frappe.get_traceback())
        results.append({"slug": c.get("slug"), "status": "failed"})

with open("/tmp/build_results.json", "w") as f:
    json.dump(results, f, indent=2)
print("BUILD_SUMMARY", len([r for r in results if r.get("status") == "skipped"]), "skipped")

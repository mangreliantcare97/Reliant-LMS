"""Refresh the references lesson of every course from the current sources register."""
import glob
import importlib.util
import json
import os

import frappe


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


SOURCES = load("/tmp/content/sources.py", "sources").SOURCES
ACCESSED = "18 December 2026"
courses = []
for p in sorted(glob.glob("/tmp/content/batch_*.py")):
    courses.extend(load(p, os.path.basename(p)[:-3]).COURSES)

updated = 0
for c in courses:
    html = [
        "<h2>References and content review</h2>",
        f"<p><strong>Content review date:</strong> {c['review_date']}. "
        "This lesson records the authoritative sources used to write the course. The lesson text and quiz "
        "questions are original synthesis; third-party pages are linked, not copied.</p>",
        "<h3>Authoritative sources</h3><ul>",
    ]
    for key in c["sources"]:
        s = SOURCES[key]
        html.append(
            f'<li><a href="{s["url"]}">{s["title"]}</a> — {s["publisher"]}, {s["date"]}. '
            f'Accessed {ACCESSED}. {s["licence"]}</li>'
        )
    html.append("</ul>")
    html.append(
        "<h3>Accessibility and safe practice</h3>"
        "<p>This course uses short sections, headings, descriptive link text and clear question wording. "
        "If you need information in another format, such as large print, easy read, audio or a different "
        "language, ask your employer or learning provider.</p>"
        "<p><strong>Limitations:</strong> " + c["limitations"] + "</p>"
        "<p><strong>No personal data:</strong> Every scenario in this course is fictional. Do not enter "
        "real patient, resident, service user, child, employee or safeguarding-case information into "
        "assessments, notes or discussion areas.</p>"
    )
    text = "".join(html)
    names = frappe.get_all("Course Lesson", filters={"course": c["slug"], "title": "References, review, limitations and accessibility"}, pluck="name")
    if not names:
        raise Exception(f"No references lesson for {c['slug']}")
    doc = frappe.get_doc("Course Lesson", names[0])
    data = json.loads(doc.content)
    for b in data["blocks"]:
        if b.get("type") == "markdown":
            b["data"]["text"] = text
    doc.content = json.dumps(data, ensure_ascii=False)
    doc.save(ignore_permissions=True)
    updated += 1

frappe.db.commit()
print("REFS_UPDATED", updated)

"""Apply content fixes to the lms-qa site: replace em dashes with spaces, set
Unsplash course thumbnails, and add one Unsplash image block to every module lesson.

Run inside the frappe container:
  cd sites && ../env/bin/python /tmp/apply_media_and_text_fixes.py
Needs /tmp/media_map.json and /tmp/courses.json.
"""
import json
import os
import random
import re
import string
import subprocess

import frappe

SITE = "lms.localhost"
BENCH = "/home/frappe/frappe-bench"
FILES_DIR = f"{BENCH}/sites/{SITE}/public/files"
URL_PREFIX = "/files"

frappe.init(site=SITE, sites_path=f"{BENCH}/sites")
frappe.connect()

with open("/tmp/media_map.json", encoding="utf-8") as f:
    media = json.load(f)
with open("/tmp/courses.json", encoding="utf-8") as f:
    courses = json.load(f)


def clean(text):
    if not text:
        return text
    text = text.replace("\u2014", " ")
    return re.sub(r" {2,}", " ", text)


def block_id():
    return "".join(random.choices(string.hexdigits.lower()[:16], k=10))


os.makedirs(FILES_DIR, exist_ok=True)
downloaded = 0
for key, url in media["sources"].items():
    path = os.path.join(FILES_DIR, f"{key}.jpg")
    if not os.path.exists(path) or os.path.getsize(path) < 5000:
        subprocess.run(
            ["curl", "-s", "-L", "-m", "90", "-o", path, url], check=True
        )
        downloaded += 1
    if os.path.getsize(path) < 5000:
        raise Exception(f"Download failed for {key}: {url}")
    file_url = f"{URL_PREFIX}/{key}.jpg"
    if not frappe.db.exists("File", {"file_url": file_url}):
        frappe.get_doc(
            {
                "doctype": "File",
                "file_url": file_url,
                "file_name": f"{key}.jpg",
                "is_private": 0,
                "folder": "Home",
            }
        ).insert(ignore_permissions=True)
print("IMAGES_DOWNLOADED", downloaded, "TOTAL", len(media["sources"]))

dash_fixed = 0
image_blocks_added = 0
for c in courses:
    slug = c["slug"]
    thumb = f"{URL_PREFIX}/{media['courses'][slug]}.jpg"
    frappe.db.set_value("LMS Course", slug, "image", thumb)

    doc = frappe.db.get_value(
        "LMS Course", slug, ["title", "short_introduction", "description", "tags"], as_dict=True
    )
    for field in ("title", "short_introduction", "description", "tags"):
        val = doc.get(field)
        if val and "\u2014" in val:
            frappe.db.set_value("LMS Course", slug, field, clean(val))
            dash_fixed += 1

    for i, mod in enumerate(c["mods"]):
        ch_name = mod["chapter"]
        ch_title = frappe.db.get_value("Course Chapter", ch_name, "title")
        if ch_title and "\u2014" in ch_title:
            frappe.db.set_value("Course Chapter", ch_name, "title", clean(ch_title))
            dash_fixed += 1

        module_key = media["modules"][slug][i]
        img_url = f"{URL_PREFIX}/{module_key}.jpg"
        main_lesson_done = False
        for lesson in mod["lessons"]:
            lname = lesson["name"]
            ltitle, content = frappe.db.get_value("Course Lesson", lname, ["title", "content"])
            changed = False
            if ltitle and "\u2014" in ltitle:
                frappe.db.set_value("Course Lesson", lname, "title", clean(ltitle))
                dash_fixed += 1
            if content and "\u2014" in content:
                content = clean(content)
                changed = True
                dash_fixed += 1
            if not main_lesson_done and not ltitle.startswith("Knowledge check"):
                data = json.loads(content or "{}")
                blocks = data.get("blocks") or []
                has_img = any(
                    b.get("type") == "image" or "<img" in json.dumps(b.get("data", {}))
                    for b in blocks
                )
                if not has_img:
                    blocks.append(
                        {
                            "id": block_id(),
                            "type": "image",
                            "data": {
                                "url": img_url,
                                "caption": "Photo: Unsplash",
                                "withBorder": False,
                                "stretched": False,
                                "withBackground": False,
                            },
                        }
                    )
                    data["blocks"] = blocks
                    content = json.dumps(data)
                    changed = True
                    image_blocks_added += 1
                main_lesson_done = True
            if changed:
                frappe.db.set_value("Course Lesson", lname, "content", content)

# quizzes, quiz question rows, question fields
for quiz in frappe.get_all("LMS Quiz", filters={"course": ["in", [c["slug"] for c in courses]]}, fields=["name", "title"]):
    if quiz.title and "\u2014" in quiz.title:
        frappe.db.set_value("LMS Quiz", quiz.name, "title", clean(quiz.title))
        dash_fixed += 1

if frappe.get_meta("LMS Quiz Question").has_field("question_detail"):
    for qq in frappe.get_all("LMS Quiz Question", fields=["name", "question_detail"]):
        if qq.question_detail and "\u2014" in qq.question_detail:
            frappe.db.set_value("LMS Quiz Question", qq.name, "question_detail", clean(qq.question_detail))
            dash_fixed += 1

q_fields = ["question"] + [f"option_{i}" for i in range(1, 11)] + [f"explanation_{i}" for i in range(1, 11)]
for q in frappe.get_all("LMS Question", fields=["name"] + q_fields):
    updates = {}
    for field in q_fields:
        val = q.get(field)
        if val and "\u2014" in val:
            updates[field] = clean(val)
    if updates:
        frappe.db.set_value("LMS Question", q.name, updates)
        dash_fixed += len(updates)

# LMS Lesson Assessment copies of question detail, if any
if frappe.get_meta("LMS Lesson Assessment").has_field("question_detail"):
    for row in frappe.get_all("LMS Lesson Assessment", fields=["name", "question_detail"]):
        if row.question_detail and "\u2014" in row.question_detail:
            frappe.db.set_value("LMS Lesson Assessment", row.name, "question_detail", clean(row.question_detail))
            dash_fixed += 1

frappe.db.commit()
print("DASH_FIXED", dash_fixed, "IMAGE_BLOCKS_ADDED", image_blocks_added)
frappe.destroy()

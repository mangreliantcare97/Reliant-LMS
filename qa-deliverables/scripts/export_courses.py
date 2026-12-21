import json

from lms.lms.course_import_export import export_course_zip

rows = []
for name in frappe.get_all("LMS Course", pluck="name", order_by="name"):
    url = export_course_zip(name, as_file=True)
    rows.append({"name": name, "title": frappe.db.get_value("LMS Course", name, "title"), "zip_url": url})
    print("EXPORTED", name, url)

with open("/tmp/course_exports.json", "w") as f:
    json.dump(rows, f, indent=2)
frappe.db.commit()

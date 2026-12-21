import json

import frappe

with open("/tmp/validation.json") as f:
    val = json.load(f)
if val["errors"]:
    raise Exception("Refusing to publish: validation errors exist: %s" % val["errors"][:5])

slugs = [c["slug"] for c in val["courses"]]
published = []
for slug in slugs:
    doc = frappe.get_doc("LMS Course", slug)
    if not doc.published:
        doc.published = 1
        doc.save(ignore_permissions=True)
    published.append({"slug": slug, "published": doc.published, "status": doc.status, "published_on": str(doc.published_on)})
frappe.db.commit()
with open("/tmp/publish_results.json", "w") as f:
    json.dump(published, f, indent=2)
print("PUBLISHED", frappe.db.count("LMS Course", {"published": 1}))
print("STATUSES", set(x["status"] for x in published))

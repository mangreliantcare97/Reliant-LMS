"""Save OpenRouter models on the site so the chat's model picker offers them.

Each model is checked with one real message first; one that does not answer is not saved.

Run inside the bench container:
  cd sites && ../env/bin/python /tmp/add_openrouter_models.py <model-id> [<model-id> ...]
"""

import sys

import frappe

frappe.init(site="lms.localhost", sites_path=".")
frappe.connect()
frappe.set_user("Administrator")

from frappe.flow.api.setup import add_model

for model_id in sys.argv[1:]:
	try:
		result = add_model("openrouter", model_id, for_chat=True)
		check = result.get("check") or {}
		print(model_id, "->", "saved" if result.get("name") else "not saved", check.get("reason") or "")
	except Exception as e:
		frappe.clear_last_message()
		print(model_id, "-> error", type(e).__name__, str(e)[:160])

frappe.db.commit()
print("models now:", frappe.get_all("Flow Model", pluck="name"))

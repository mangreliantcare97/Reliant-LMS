"""Asking the model for one answer, without Flow.

Flow ran each of Learning's writers as an agent that could call tools. The ones
that only produce an answer -- the outcome writer first -- are asked directly
instead: the same prompt text, and JSON this app reads.

Nothing here needs a Flow doctype, so it runs on a site that has only the
OpenRouter key.
"""

import json
import re

import frappe
from frappe import _

from lms.lms.ai import openrouter


def enabled() -> bool:
	"""Whether the site has the one thing this needs: a key in LMS Settings."""
	return openrouter.is_configured()


def ask_json(system: str, user: str, schema: dict, *, max_tokens: int = 4000) -> dict:
	"""One JSON object, from the prompt and the shape it must take."""
	instruction = (
		"Answer with one JSON object and nothing else: no prose, no code fence. "
		"It must match this JSON Schema:\n" + json.dumps(schema)
	)
	reply = openrouter.call_openrouter(
		[
			{"role": "system", "content": system},
			{"role": "system", "content": instruction},
			{"role": "user", "content": user},
		],
		max_tokens=max_tokens,
	)
	return parse_json(reply)


def parse_json(reply: str) -> dict:
	"""The object in a reply, whatever wrapping the model put around it."""
	text = (reply or "").strip()
	fence = re.search(r"```(?:json)?\s*(.+?)```", text, re.DOTALL)
	if fence:
		text = fence.group(1).strip()
	start, end = text.find("{"), text.rfind("}")
	if start == -1 or end <= start:
		frappe.throw(_("The AI's answer was not readable. Try again."), title=_("AI Error"))
	try:
		data = json.loads(text[start : end + 1])
	except ValueError:
		frappe.throw(_("The AI's answer was not readable. Try again."), title=_("AI Error"))
	if not isinstance(data, dict):
		frappe.throw(_("The AI's answer was not readable. Try again."), title=_("AI Error"))
	return data


def text_of(value) -> str:
	"""One line of text from a value a model may have sent in another shape."""
	if isinstance(value, str):
		return value.strip()
	if isinstance(value, (int, float)):
		return str(value)
	return ""

"""OpenRouter, called straight from this app with the key an administrator saves.

Flow owned the provider, the model and the server that spent them. A site that
teaches with one OpenRouter model needs none of that: the key in LMS Settings is
enough, and this module is the one place that spends it.

Nothing here logs the key or hands it back to a page. Failures become a sentence
a person can act on, because the provider's own answer names internals.
"""

import frappe
import requests
from frappe import _
from frappe.utils import cstr, get_url
from frappe.utils.password import get_decrypted_password

API_URL = "https://openrouter.ai/api/v1/chat/completions"
DEFAULT_MODEL = "nvidia/llama-3.1-nemotron-ultra-253b-v1:free"
# Connect, then read. A learner waits on a lesson reply, so this gives up rather
# than hold the request open.
TIMEOUT = (10, 60)
KEY_FIELD = "openrouter_api_key"
MODEL_FIELD = "openrouter_model"


def api_key() -> str | None:
	"""The saved key, decrypted. Not logged, and not returned by any endpoint."""
	key = get_decrypted_password("LMS Settings", "LMS Settings", KEY_FIELD, raise_exception=False)
	return (key or "").strip() or None


def is_configured() -> bool:
	"""Whether an administrator has saved a key, which is all this site needs."""
	return bool(api_key())


def model() -> str:
	"""The model an admin chose, else the free one this app ships with."""
	return (frappe.db.get_single_value("LMS Settings", MODEL_FIELD) or "").strip() or DEFAULT_MODEL


def status() -> dict:
	"""What an admin's page may show: whether a key is saved, and the model name.
	The key itself never leaves the server."""
	return {"ready": bool(api_key()), "model": model()}


def call_openrouter(
	messages: list[dict],
	*,
	model_name: str | None = None,
	max_tokens: int = 2000,
	temperature: float = 0.2,
) -> str:
	"""One chat completion, as text.

	Raises `frappe.ValidationError` with a plain sentence when there is no key,
	the key is refused, the free plan is busy, or OpenRouter does not answer.
	"""
	key = api_key()
	if not key:
		frappe.throw(
			_(
				"OpenRouter is not set up yet. An administrator adds an API key in Settings, on the Services page."
			),
			title=_("AI Not Set Up"),
		)

	payload = {
		"model": model_name or model(),
		"messages": messages,
		"max_tokens": max_tokens,
		"temperature": temperature,
	}
	headers = {
		"Authorization": f"Bearer {key}",
		"Content-Type": "application/json",
		# OpenRouter asks for these to attribute a request. They are not secrets.
		"HTTP-Referer": get_url(),
		"X-Title": "Frappe Learning",
	}

	try:
		response = requests.post(API_URL, json=payload, headers=headers, timeout=TIMEOUT)
	except requests.Timeout:
		frappe.throw(_("OpenRouter did not answer in time. Try again."), title=_("AI Slow to Answer"))
	except requests.RequestException:
		frappe.throw(_("OpenRouter could not be reached. Try again in a moment."), title=_("AI Unreachable"))

	if response.status_code in (401, 403):
		frappe.throw(
			_("OpenRouter refused the API key. Check the key in Settings, then try again."),
			title=_("AI Key Refused"),
		)
	if response.status_code == 429:
		frappe.throw(
			_("The AI is busy right now. Wait a minute, then try again."), title=_("AI Busy")
		)
	if response.status_code >= 400:
		# The status and the provider's own words, never the request headers.
		frappe.log_error("OpenRouter refused a request", _refusal(response))
		frappe.throw(
			_("The AI could not answer this time. Try again in a moment."), title=_("AI Error")
		)

	try:
		content = response.json()["choices"][0]["message"]["content"]
	except (ValueError, KeyError, IndexError, TypeError):
		frappe.log_error("OpenRouter sent no answer", cstr(response.text)[:1000])
		frappe.throw(_("The AI sent back nothing usable. Try again."), title=_("AI Error"))

	text = cstr(content).strip()
	if not text:
		frappe.throw(_("The AI sent back nothing usable. Try again."), title=_("AI Error"))
	return text


def _refusal(response) -> str:
	"""Enough to debug a refusal, without a key or a person's message in the log."""
	return f"HTTP {response.status_code}: {cstr(response.text)[:500]}"

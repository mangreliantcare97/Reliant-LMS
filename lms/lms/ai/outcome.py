"""Suggesting what a course's learners should be able to do, from its material, for its author to edit."""

import frappe
from frappe import _

from lms.lms.ai import direct, material, owner, setup

SUGGESTED = "lms_course_outcome:{session}"


# The shape the writer's answer must take, for the call that does not use a tool schema.
OUTCOME_SCHEMA = {
	"type": "object",
	"required": ["options"],
	"properties": {
		"options": {
			"type": "array",
			"minItems": 1,
			"maxItems": 3,
			"items": {
				"type": "object",
				"required": ["label", "outcome"],
				"properties": {
					"label": {
						"type": "string",
						"description": "Two to four words naming its angle",
					},
					"outcome": {
						"type": "string",
						"description": "What people should be able to do, two to four short sentences",
					},
				},
			},
		},
	},
}


def suggest(goal_name: str) -> str:
	"""Ask the outcome writer for a draft. Returns the id its page polls with."""
	from lms.lms.ai.course_plan import material_for

	goal = frappe.get_doc("LMS Course", goal_name)
	if direct.enabled():
		# One answer, no session to wait on: the page has its options already.
		return _suggest_direct(goal)
	from frappe.flow.lib.session import new_session

	if material.is_reading(goal.name):
		frappe.throw(_("Still reading your material. Try again once it's done."), title=_("Still Reading"))
	if not material.course_sources(goal.name):
		frappe.throw(
			_("Add your material first, so the suggestion comes from it."), title=_("No Material Yet")
		)
	with owner.as_system():
		setup.ensure_agents()
	session = new_session(
		setup.OUTCOME_WRITER, title=_("Outcome for {0}").format(goal.title), approval_mode="Auto-approve"
	)
	session.chat(_request(goal, material_for(goal)))
	return session.name


def _request(goal, material_text: str) -> str:
	"""What the writer is told, whichever way it is asked."""
	from lms.lms.ai.course_plan import UNTITLED

	return "\n".join(
		[
			f"Goal: {goal.name}",
			f"Title: {goal.title if goal.title != UNTITLED else 'Not set'}",
			f"What the admin wrote so far: {(goal.ai_goal or '').strip() or 'Nothing yet'}",
			"",
			"Material:",
			material_text or "None",
		]
	)


def _suggest_direct(goal) -> str:
	"""The writer's options from one call, stored where the page already looks."""
	from lms.lms.ai import prompts

	session = frappe.generate_hash(length=12)
	options = _options_from(
		direct.ask_json(prompts.OUTCOME_WRITER, _request(goal, ""), OUTCOME_SCHEMA)
	)
	if not options:
		frappe.throw(_("No suggestion came through. Try again."), title=_("No Suggestion"))
	offer(goal.name, session, options)
	return session


def _options_from(data: dict) -> list[dict]:
	"""The usable options in an answer, in the shape `offer` keeps."""
	options = []
	for row in data.get("options") or []:
		if not isinstance(row, dict):
			continue
		label = direct.text_of(row.get("label"))
		outcome = direct.text_of(row.get("outcome"))
		if label and outcome:
			options.append({"label": label, "outcome": outcome})
	return options[:3]


def offer(goal_name: str, session: str, options: list[dict]) -> None:
	"""Keep the options for the admin's page to pick up; the goal itself is not changed."""
	options = [
		{"label": option["label"].strip(), "outcome": option["outcome"].strip()}
		for option in options
		if option.get("outcome", "").strip()
	]
	frappe.cache.set_value(
		SUGGESTED.format(session=session),
		{"goal": goal_name, "options": options},
		expires_in_sec=60 * 60,
	)


def state(session: str) -> dict:
	"""Whether the suggestion is still being written, and the text or a plain error once it ends."""
	suggestion = frappe.cache.get_value(SUGGESTED.format(session=session))
	if suggestion:
		return {"running": False, "options": suggestion["options"], "error": None}
	if direct.enabled():
		# A direct answer is stored before the page asks, so an id with nothing
		# behind it is over, not running.
		return {
			"running": False,
			"options": [],
			"error": _("No suggestion came through. Try again."),
		}
	from frappe.flow.lib.session import sync_with_retry

	from lms.lms.ai.setup import friendly_error
	sync_with_retry(frappe.get_doc("Flow Session", session))
	run = frappe.db.get_value(
		"Flow Run",
		{"session": session},
		["status", "error", "output"],
		as_dict=True,
		order_by="creation desc",
	)
	if not run or run.status not in ("Completed", "Failed", "Denied"):
		return {"running": True, "options": [], "error": None}
	# A writer that declines says why, such as material that doesn't cover the course, and that
	# reason is the most useful thing the admin can read.
	reason = (run.output or "").strip() if run.status == "Completed" else ""
	return {
		"running": False,
		"options": [],
		"error": friendly_error(run.error) or reason or _("No suggestion came through. Try again."),
	}

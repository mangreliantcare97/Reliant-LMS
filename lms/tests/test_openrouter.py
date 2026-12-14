# Copyright (c) 2026, Frappe and Contributors
# See license.txt

from unittest.mock import Mock, patch

import frappe

from lms.lms import api
from lms.lms.ai import connect, direct, openrouter, outcome
from lms.lms.test_helpers import BaseTestUtils


class TestOpenRouter(BaseTestUtils):
	"""One key in LMS Settings, and one helper that spends it. The key never comes
	back out of the server, and a failure becomes a sentence, not a stack trace."""

	def setUp(self):
		super().setUp()
		frappe.set_user("Administrator")
		frappe.db.set_single_value("LMS Settings", "openrouter_model", openrouter.DEFAULT_MODEL)

	def _reply(self, text="A reply from the model."):
		response = Mock(status_code=200)
		response.json.return_value = {
			"choices": [{"message": {"role": "assistant", "content": text}}]
		}
		response.text = "{}"
		return response

	def test_it_sends_the_messages_and_returns_the_text(self):
		with (
			patch.object(openrouter, "api_key", return_value="sk-secret"),
			patch.object(openrouter.requests, "post", return_value=self._reply()) as post,
		):
			text = openrouter.call_openrouter([{"role": "user", "content": "Hi"}])

		self.assertEqual(text, "A reply from the model.")
		self.assertEqual(post.call_args.args[0], "https://openrouter.ai/api/v1/chat/completions")
		self.assertEqual(post.call_args.kwargs["timeout"], openrouter.TIMEOUT)
		self.assertEqual(post.call_args.kwargs["headers"]["Authorization"], "Bearer sk-secret")
		self.assertEqual(post.call_args.kwargs["json"]["model"], openrouter.DEFAULT_MODEL)

	def test_it_asks_the_model_the_admin_chose(self):
		frappe.db.set_single_value("LMS Settings", "openrouter_model", "anthropic/claude-sonnet-5")
		with (
			patch.object(openrouter, "api_key", return_value="sk-secret"),
			patch.object(openrouter.requests, "post", return_value=self._reply()) as post,
		):
			openrouter.call_openrouter([{"role": "user", "content": "Hi"}])

		self.assertEqual(post.call_args.kwargs["json"]["model"], "anthropic/claude-sonnet-5")

	def test_without_a_key_it_says_so_and_calls_nobody(self):
		with (
			patch.object(openrouter, "api_key", return_value=None),
			patch.object(openrouter.requests, "post") as post,
			self.assertRaises(frappe.ValidationError) as caught,
		):
			openrouter.call_openrouter([{"role": "user", "content": "Hi"}])

		post.assert_not_called()
		self.assertIn("OpenRouter is not set up yet", str(caught.exception))

	def test_a_refused_key_gets_a_plain_sentence_without_the_key(self):
		refused = Mock(status_code=401)
		refused.text = '{"error": "invalid api key"}'
		with (
			patch.object(openrouter, "api_key", return_value="sk-secret"),
			patch.object(openrouter.requests, "post", return_value=refused),
			self.assertRaises(frappe.ValidationError) as caught,
		):
			openrouter.call_openrouter([{"role": "user", "content": "Hi"}])

		self.assertIn("refused the API key", str(caught.exception))
		self.assertNotIn("sk-secret", str(caught.exception))

	def test_a_slow_answer_gives_up_instead_of_holding_the_request(self):
		with (
			patch.object(openrouter, "api_key", return_value="sk-secret"),
			patch.object(openrouter.requests, "post", side_effect=openrouter.requests.Timeout),
			self.assertRaises(frappe.ValidationError) as caught,
		):
			openrouter.call_openrouter([{"role": "user", "content": "Hi"}])

		self.assertIn("did not answer in time", str(caught.exception))

	def test_an_unreachable_host_is_not_a_stack_trace(self):
		with (
			patch.object(openrouter, "api_key", return_value="sk-secret"),
			patch.object(
				openrouter.requests, "post", side_effect=openrouter.requests.ConnectionError
			),
			self.assertRaises(frappe.ValidationError) as caught,
		):
			openrouter.call_openrouter([{"role": "user", "content": "Hi"}])

		self.assertIn("could not be reached", str(caught.exception))

	def test_a_server_error_does_not_pass_the_provider_text_on(self):
		broken = Mock(status_code=500)
		broken.text = "Traceback: internal details"
		with (
			patch.object(openrouter, "api_key", return_value="sk-secret"),
			patch.object(openrouter.requests, "post", return_value=broken),
			self.assertRaises(frappe.ValidationError) as caught,
		):
			openrouter.call_openrouter([{"role": "user", "content": "Hi"}])

		self.assertNotIn("internal details", str(caught.exception))

	def test_a_learner_cannot_read_the_key(self):
		learner = self._create_user(
			f"orkey-{frappe.generate_hash(length=6)}@example.com", "Lee", "Learner", ["LMS Student"]
		)
		frappe.set_user(learner.name)

		self.assertFalse(frappe.has_permission("LMS Settings", "read"))
		# The settings page every visitor loads is an allowlist, and the key is not on it.
		self.assertNotIn("openrouter_api_key", api.get_lms_settings())

	def test_status_says_whether_a_key_is_saved_without_the_key(self):
		with patch.object(openrouter, "api_key", return_value="sk-secret"):
			state = openrouter.status()

		self.assertEqual(state, {"ready": True, "model": openrouter.DEFAULT_MODEL})


class TestConnectOpenRouter(BaseTestUtils):
	"""One working key is the whole setup: Learning saves it and is ready, with no
	Flow provider, model or server behind it."""

	def setUp(self):
		super().setUp()
		frappe.set_user("Administrator")

	def test_a_working_key_is_saved_and_makes_ai_ready(self):
		with patch.object(openrouter, "call_openrouter", return_value="ready"):
			result = connect.connect("openrouter", " sk-or-good ", source="test")

		self.assertTrue(result["ok"])
		self.assertEqual(result["provider"], "openrouter")
		self.assertEqual(result["chat_model"], openrouter.DEFAULT_MODEL)
		# Stored as Frappe's encrypted password, and read back decrypted.
		self.assertEqual(openrouter.api_key(), "sk-or-good")

	def test_a_refused_key_is_not_saved_and_says_why(self):
		refused = frappe.ValidationError(
			"OpenRouter refused the API key. Check the key in Settings, then try again."
		)
		with (
			patch.object(openrouter, "call_openrouter", side_effect=refused),
			patch("frappe.utils.password.set_encrypted_password") as save,
		):
			result = connect.connect("openrouter", "sk-or-bad", source="test")

		save.assert_not_called()
		self.assertFalse(result["ok"])
		self.assertIn("refused the API key", result["message"])
		self.assertNotIn("sk-or-bad", result["message"])

	def test_an_empty_key_is_refused_before_any_call(self):
		with (
			patch.object(openrouter, "call_openrouter") as call,
			patch("frappe.utils.password.set_encrypted_password") as save,
		):
			result = connect.connect("openrouter", "   ", source="test")

		call.assert_not_called()
		save.assert_not_called()
		self.assertFalse(result["ok"])

	def test_a_learner_cannot_connect(self):
		learner = self._create_user(
			f"orconn-{frappe.generate_hash(length=6)}@example.com", "Lee", "Learner", ["LMS Student"]
		)
		frappe.set_user(learner.name)

		with (
			patch.object(openrouter, "call_openrouter", return_value="ready"),
			patch("frappe.utils.password.set_encrypted_password") as save,
			self.assertRaises(frappe.PermissionError),
		):
			connect.connect("openrouter", "sk-or-good", source="test")

		save.assert_not_called()

	def test_status_reads_the_saved_key_before_flow(self):
		with patch.object(openrouter, "is_configured", return_value=True):
			state = connect.status()

		self.assertTrue(state["ready"])
		self.assertEqual(state["provider"], "openrouter")
		self.assertEqual(state["chat_provider"], "openrouter")
		self.assertEqual(state["chat_model"], openrouter.DEFAULT_MODEL)


class TestDirectAnswer(BaseTestUtils):
	"""One question, one JSON answer: the shape the writers use now that no Flow
	agent has to be woken for them."""

	def test_the_object_is_found_inside_a_code_fence(self):
		self.assertEqual(direct.parse_json('```json\n{"a": 1}\n```'), {"a": 1})

	def test_the_object_is_found_inside_prose(self):
		self.assertEqual(direct.parse_json('Here it is: {"a": 1} — thanks'), {"a": 1})

	def test_a_reply_without_an_object_is_refused(self):
		with self.assertRaises(frappe.ValidationError):
			direct.parse_json("I would suggest three options.")


class TestDirectOutcome(BaseTestUtils):
	"""The outcome writer with a key and no Flow: one call, its options where the
	page already looks for them."""

	def setUp(self):
		super().setUp()
		frappe.set_user("Administrator")

	def _course(self) -> str:
		hash = frappe.generate_hash(length=6)
		return (
			frappe.get_doc(
				{
					"doctype": "LMS Course",
					"title": f"Outcome {hash}",
					"short_introduction": "Placeholder",
					"description": "<p>Placeholder</p>",
					"built_with_ai": 1,
					"ai_goal": "Handle a refund request calmly",
				}
			)
			.insert()
			.name
		)

	def test_one_call_answers_and_the_page_finds_the_options(self):
		course = self._course()
		reply = (
			'```json\n{"options": [{"label": "Start with the apology", '
			'"outcome": "Apologise, then find the facts."}]}\n```'
		)
		with (
			patch.object(direct, "enabled", return_value=True),
			patch.object(openrouter, "call_openrouter", return_value=reply) as call,
		):
			session = outcome.suggest(course)

		self.assertEqual(call.call_count, 1)
		state = outcome.state(session)
		self.assertFalse(state["running"])
		self.assertIsNone(state["error"])
		self.assertEqual(
			state["options"],
			[{"label": "Start with the apology", "outcome": "Apologise, then find the facts."}],
		)

	def test_a_reply_that_is_not_readable_says_so(self):
		course = self._course()
		with (
			patch.object(direct, "enabled", return_value=True),
			patch.object(openrouter, "call_openrouter", return_value="I would suggest…"),
			self.assertRaises(frappe.ValidationError),
		):
			outcome.suggest(course)

	def test_an_answer_with_no_options_is_not_kept(self):
		course = self._course()
		with (
			patch.object(direct, "enabled", return_value=True),
			patch.object(openrouter, "call_openrouter", return_value='{"options": []}'),
			self.assertRaises(frappe.ValidationError),
		):
			outcome.suggest(course)

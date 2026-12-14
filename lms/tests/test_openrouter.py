# Copyright (c) 2026, Frappe and Contributors
# See license.txt

from unittest.mock import Mock, patch

import frappe

from lms.lms import api
from lms.lms.ai import openrouter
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

import tempfile
import unittest
from pathlib import Path

from piezo_synth.llm import ClaudeClient, claude_cost_usd

KEY = "sk-ant-test-0000"
BODY = {"content": [{"type": "thinking", "thinking": ""}, {"type": "text", "text": " {\"a\": 1} "}],
        "stop_reason": "end_turn",
        "usage": {"input_tokens": 1000, "cache_read_input_tokens": 0, "cache_creation_input_tokens": 0,
                  "output_tokens": 5000}}


class _Resp:
    def __init__(self, status, body, text=""):
        self.status_code, self._body, self.text = status, body, text

    def json(self):
        return self._body


def recorder(calls, replies):
    def post(url, json, timeout, headers):
        calls.append({"url": url, "json": json, "headers": headers})
        r = replies[min(len(calls) - 1, len(replies) - 1)]
        if isinstance(r, Exception):
            raise r
        return r
    return post


class ClaudeClientTest(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.key = Path(self.dir.name) / ".anthropic-key"
        self.key.write_text(KEY + "\n")

    def tearDown(self):
        self.dir.cleanup()

    def client(self, replies, **kw):
        calls = []
        c = ClaudeClient("claude-opus-5-5", key_file=self.key, post=recorder(calls, replies),
                         sleep=lambda s: None, **kw)
        return c, calls

    def test_request_moves_system_to_top_level_and_sends_no_sampling_params(self):
        c, calls = self.client([_Resp(200, BODY)])
        c.ask([{"role": "system", "content": "rules"}, {"role": "user", "content": "go"}], think=True)
        body, headers = calls[0]["json"], calls[0]["headers"]
        self.assertEqual(calls[0]["url"], "https://api.anthropic.com/v1/messages")
        self.assertEqual(body["model"], "claude-opus-5-5")
        self.assertEqual(body["system"], "rules")
        self.assertEqual(body["messages"], [{"role": "user", "content": "go"}])
        self.assertEqual(body["thinking"], {"type": "adaptive"})
        self.assertEqual(body["output_config"], {"effort": "medium"})
        self.assertNotIn("temperature", body)
        self.assertEqual(headers["x-api-key"], KEY)
        self.assertIn("anthropic-version", headers)

    def test_think_off_uses_low_effort(self):
        c, calls = self.client([_Resp(200, BODY)])
        c.ask([{"role": "user", "content": "go"}], think=False)
        self.assertEqual(calls[0]["json"]["output_config"], {"effort": "low"})

    def test_reply_text_and_usage(self):
        c, _ = self.client([_Resp(200, BODY)])
        r = c.ask([{"role": "user", "content": "go"}], think=True)
        self.assertEqual(r.answer, '{"a": 1}')
        self.assertEqual((r.prompt_tokens, r.completion_tokens, r.finish), (1000, 5000, "end_turn"))
        self.assertIsNone(r.error)
        # Opus 5.5: 1000 x 4 + 5000 x 20 per million
        self.assertAlmostEqual(c.spent_usd, 0.104)

    def test_cached_input_counts_as_prompt_tokens_at_cache_prices(self):
        usage = {"input_tokens": 100, "cache_read_input_tokens": 1000, "cache_creation_input_tokens": 200,
                 "output_tokens": 0}
        self.assertAlmostEqual(claude_cost_usd("claude-opus-5-5", usage), (100 * 4 + 1000 * 0.2 + 200 * 5) / 1e6)

    def test_refusal_is_an_error(self):
        c, _ = self.client([_Resp(200, dict(BODY, stop_reason="refusal"))])
        r = c.ask([{"role": "user", "content": "go"}], think=True)
        self.assertIn("refusal", r.error)

    def test_cost_cap_stops_calls(self):
        c, calls = self.client([_Resp(200, BODY)], max_cost_usd=0.15)
        c.ask([{"role": "user", "content": "go"}], think=True)
        c.ask([{"role": "user", "content": "go"}], think=True)    # spent 0.208 now
        r = c.ask([{"role": "user", "content": "go"}], think=True)
        self.assertEqual(len(calls), 2)
        self.assertIn("cost cap", r.error)

    def test_rate_limit_is_retried_but_bad_request_is_not(self):
        c, calls = self.client([_Resp(429, {}, "slow down"), _Resp(200, BODY)])
        self.assertIsNone(c.ask([{"role": "user", "content": "go"}], think=True).error)
        c2, calls2 = self.client([_Resp(400, {}, "bad")])
        self.assertIsNotNone(c2.ask([{"role": "user", "content": "go"}], think=True).error)
        self.assertEqual((len(calls), len(calls2)), (2, 1))

    def test_errors_never_contain_the_key(self):
        c, _ = self.client([_Resp(401, {}, f"invalid x-api-key {KEY}")])
        r = c.ask([{"role": "user", "content": "go"}], think=True)
        self.assertNotIn(KEY, r.error)

    def test_missing_key_file_fails_at_construction(self):
        with self.assertRaises(SystemExit):
            ClaudeClient("claude-opus-5-5", key_file=Path(self.dir.name) / "none")

    def test_relay_base_url_uses_bearer_auth(self):
        calls = []
        c = ClaudeClient("claude-opus-5-5", key_file=self.key, base_url="https://relay.example.com/",
                         post=recorder(calls, [_Resp(200, BODY)]), sleep=lambda s: None)
        c.ask([{"role": "user", "content": "go"}], think=True)
        self.assertEqual(calls[0]["url"], "https://relay.example.com/v1/messages")
        self.assertEqual(calls[0]["headers"]["Authorization"], f"Bearer {KEY}")

    def test_unknown_model_is_rejected(self):
        with self.assertRaises(ValueError):
            ClaudeClient("claude-nonexistent", key_file=self.key)


if __name__ == "__main__":
    unittest.main()

import unittest

from piezo_synth.llm import GemmaClient, LLMReply, ScriptedLLM, json_from, proposals_from


class _Resp:
    def __init__(self, status, body):
        self.status_code, self._body = status, body

    def json(self):
        return self._body

    def raise_for_status(self):
        if self.status_code >= 400:
            raise RuntimeError(f"HTTP {self.status_code}")


BODY = {"choices": [{"finish_reason": "stop",
                     "message": {"content": " {\"a\": 1} ", "reasoning": "thought hard"}}],
        "usage": {"prompt_tokens": 120, "completion_tokens": 800,
                  "completion_tokens_details": {"reasoning_tokens": 650}}}


def post_returning(calls, status=200, body=BODY, exc=None):
    def post(url, json, timeout):
        calls.append(json)
        if exc:
            raise exc
        return _Resp(status, body)
    return post


class LLMTest(unittest.TestCase):
    def test_ask_parses_usage_and_reasoning(self):
        calls = []
        r = GemmaClient(post=post_returning(calls)).ask([{"role": "user", "content": "x"}], think=True)
        self.assertEqual((r.prompt_tokens, r.completion_tokens, r.reasoning_tokens), (120, 800, 650))
        self.assertEqual(r.reasoning, "thought hard")
        self.assertEqual(r.answer, '{"a": 1}')
        self.assertIsNone(r.error)
        self.assertTrue(calls[0]["chat_template_kwargs"]["enable_thinking"])
        self.assertEqual(calls[0]["max_tokens"], 16384)
        self.assertEqual(calls[0]["model"], "google/gemma-4-31b")

    def test_ask_retries_then_reports_error(self):
        calls, sleeps = [], []
        c = GemmaClient(post=post_returning(calls, status=503), sleep=sleeps.append)
        r = c.ask([{"role": "user", "content": "x"}], think=True)
        self.assertTrue(r.error)
        self.assertEqual(len(calls), 3)
        self.assertEqual(r.answer, "")
        self.assertEqual(len(sleeps), 2)

    def test_connection_error_retried(self):
        calls = []
        r = GemmaClient(post=post_returning(calls, exc=ConnectionError("down")), sleep=lambda s: None).ask(
            [{"role": "user", "content": "x"}], think=False)
        self.assertEqual(len(calls), 3)
        self.assertIn("down", r.error)

    def test_read_timeout_not_retried(self):
        class ReadTimeout(Exception):
            pass
        calls = []
        r = GemmaClient(post=post_returning(calls, exc=ReadTimeout("read timed out")), sleep=lambda s: None).ask(
            [{"role": "user", "content": "x"}], think=True)
        self.assertEqual(len(calls), 1)
        self.assertIn("ReadTimeout", r.error)

    def test_timeout_override(self):
        seen = []

        def post(url, json, timeout):
            seen.append(timeout)
            return _Resp(200, BODY)
        GemmaClient(post=post, timeout=900).ask([{"role": "user", "content": "x"}], think=True, timeout=42)
        self.assertEqual(seen, [42])

    def test_4xx_not_retried(self):
        calls = []
        r = GemmaClient(post=post_returning(calls, status=400), sleep=lambda s: None).ask(
            [{"role": "user", "content": "x"}], think=False)
        self.assertEqual(len(calls), 1)
        self.assertTrue(r.error)

    def test_json_from_fenced_and_nested(self):
        self.assertEqual(json_from('blah ```json\n{"components": [{"id": "R1"}]}\n``` x')["components"][0]["id"], "R1")
        self.assertEqual(json_from('text {"a": {"b": 1}} {"components": []}'), {"components": []})
        self.assertEqual(json_from('only {"a": {"b": 1}} here'), {"a": {"b": 1}})
        self.assertIsNone(json_from("no json"))
        self.assertIsNone(json_from(""))

    def test_429_is_retried(self):
        calls, slept = [], []
        r = GemmaClient(post=post_returning(calls, status=429, body={}), sleep=slept.append, retries=3).ask(
            [{"role": "user", "content": "x"}], think=False)
        self.assertEqual(len(calls), 3)
        self.assertIn("429", r.error)

    def test_proposals_from_list_wrapper(self):
        text = 'Here:' + chr(10) + '```json' + chr(10) + '{"proposals": [{"name": "a", "components": []}, {"name": "b", "components": []}, 3]}' + chr(10) + '```'
        self.assertEqual([p["name"] for p in proposals_from(text)], ["a", "b"])

    def test_proposals_from_bare_object_and_list(self):
        self.assertEqual(proposals_from('x {"name": "a", "components": [{"id": "C1"}]} y')[0]["name"], "a")
        self.assertEqual(len(proposals_from('[{"components": []}, {"components": []}]')), 2)

    def test_proposals_from_unfenced_wrapper_not_split(self):
        text = '{"proposals": [{"name": "a", "components": [{"id": "D1"}]}]} trailing'
        self.assertEqual(len(proposals_from(text)), 1)
        self.assertIsNone(proposals_from("no json"))

    def test_scripted_llm(self):
        s = ScriptedLLM(["one", LLMReply(error="503")])
        self.assertEqual(s.ask([{"role": "user", "content": "a"}], think=True).answer, "one")
        self.assertEqual(s.ask([], think=True).error, "503")
        self.assertEqual(s.ask([], think=True).error, "503")     # repeats the last
        self.assertEqual(len(s.received), 3)


if __name__ == "__main__":
    unittest.main()


class GatewayTest(unittest.TestCase):
    """LiteLLM gateway on Panda: bearer key from a file, never echoed in errors."""

    def key_file(self, key="sk-test-123456"):
        import tempfile
        from pathlib import Path
        f = Path(tempfile.mkdtemp()) / "key"
        f.write_text(key + "\n", encoding="utf-8")
        return str(f)

    def test_bearer_header_and_key_scrubbed(self):
        from piezo_synth.llm import LITELLM_MODEL, LITELLM_URL
        seen = []

        def post(url, json, timeout, headers=None):
            seen.append((url, headers))
            r = _Resp(401, {})
            r.text = "invalid key sk-test-123456"
            return r
        c = GemmaClient(url=LITELLM_URL, model=LITELLM_MODEL, api_key_file=self.key_file(), post=post,
                        sleep=lambda s: None)
        r = c.ask([{"role": "user", "content": "x"}], think=True)
        self.assertEqual(seen[0][1]["Authorization"], "Bearer sk-test-123456")
        self.assertTrue(seen[0][0].startswith("http://litellm."))
        self.assertEqual(LITELLM_MODEL, "gemma-4-31b-think")
        self.assertIn("HTTP 401", r.error)
        self.assertNotIn("sk-test-123456", r.error)

    def test_gateway_backoff(self):
        statuses = [429, 503, 200]
        slept = []

        def post(url, json, timeout, headers=None):
            return _Resp(statuses.pop(0), BODY)
        c = GemmaClient(api_key_file=self.key_file(), post=post, sleep=slept.append, retries=3, backoff=5.0)
        r = c.ask([{"role": "user", "content": "x"}], think=True)
        self.assertIsNone(r.error)
        self.assertEqual(slept, [5.0, 10.0])

    def test_key_file_must_hold_one_token(self):
        # a key with an inner newline would end up, escaped, in a requests error message
        with self.assertRaises(SystemExit) as cm:
            GemmaClient(api_key_file=self.key_file("sk-abc\ndef"))
        self.assertNotIn("sk-abc", str(cm.exception))
        c = GemmaClient(api_key_file=self.key_file("\ufeffsk-ok-123"))   # a BOM from a Windows editor
        self.assertEqual(c._key, "sk-ok-123")

    def test_missing_key_file_is_a_clear_error(self):
        with self.assertRaises(SystemExit):
            GemmaClient(api_key_file="/nonexistent/key")


class OtherModelTest(unittest.TestCase):
    """A second model (gpt-oss) served by vLLM in a Panda GPU job, reached through an endpoint file."""

    def test_reasoning_effort_style_for_gpt_oss(self):
        calls = []
        c = GemmaClient(url="http://10.0.0.5:8000/v1/chat/completions", model="gpt-oss-120b",
                        reasoning="effort", post=post_returning(calls))
        c.ask([{"role": "user", "content": "x"}], think=True)
        c.ask([{"role": "user", "content": "x"}], think=False)
        self.assertEqual([b["reasoning_effort"] for b in calls], ["high", "low"])
        self.assertTrue(all("chat_template_kwargs" not in b for b in calls))
        self.assertEqual(calls[0]["model"], "gpt-oss-120b")

    def test_client_from_endpoint_file(self):
        import json
        import tempfile
        from pathlib import Path
        from piezo_synth.llm import client_from_endpoint
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "endpoint.json"
            p.write_text(json.dumps({"url": "http://10.0.0.5:8000/v1/chat/completions", "model": "gpt-oss-120b",
                                     "reasoning": "effort"}))
            c = client_from_endpoint(p)
            self.assertEqual((c.url, c.model, c.reasoning), ("http://10.0.0.5:8000/v1/chat/completions",
                                                            "gpt-oss-120b", "effort"))
            with self.assertRaises(SystemExit) as e:
                client_from_endpoint(Path(d) / "missing.json")
            self.assertIn("panda_llm_server", str(e.exception))

    def test_client_from_endpoint_forwards_api_key_file_and_timeout(self):
        import json
        import tempfile
        from pathlib import Path
        from piezo_synth.llm import client_from_endpoint
        with tempfile.TemporaryDirectory() as d:
            kf = Path(d) / "litellm.key"
            kf.write_text("sk-endpoint-secret\n", encoding="utf-8")
            p = Path(d) / "endpoint.json"
            p.write_text(json.dumps({
                "url": "http://litellm.local:4000/v1/chat/completions",
                "model": "gpt-oss-20b-vllm",
                "reasoning": "effort",
                "api_key_file": str(kf),
                "timeout": 240,
            }), encoding="utf-8")
            c = client_from_endpoint(p)
            self.assertEqual(c.timeout, 240.0)
            self.assertEqual(c._key, "sk-endpoint-secret")
            seen = []

            def post(url, json, timeout, headers=None):
                seen.append((url, timeout, headers))
                return _Resp(200, BODY)
            c.post = post
            r = c.ask([{"role": "user", "content": "x"}], think=True)
            self.assertIsNone(r.error)
            self.assertEqual(seen[0][1], 240.0)
            self.assertEqual(seen[0][2]["Authorization"], "Bearer sk-endpoint-secret")

    def test_default_client_is_unchanged(self):
        c = GemmaClient()
        self.assertEqual((c.model, c.reasoning), ("google/gemma-4-31b", "template"))

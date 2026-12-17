"""Client for an OpenAI-compatible chat endpoint (the cluster's Gemma 4 31B by default, or a model served by
tools/panda_llm_server.py), and a scripted stand-in."""
from __future__ import annotations

import json
import re
import time
from dataclasses import dataclass
from typing import Callable, List, Optional

URL = "http://gemma-4-31b.cpd-instance.svc:3000/v1/chat/completions"
MODEL = "google/gemma-4-31b"
# sampling defaults of GemmaClient.ask (think on / off)
THINK_DEFAULTS = {"max_tokens": 16384, "temperature": 1.0}
NO_THINK_DEFAULTS = {"max_tokens": 2048, "temperature": 0.3}


@dataclass
class LLMReply:
    answer: str = ""
    reasoning: str = ""
    seconds: float = 0.0
    prompt_tokens: Optional[int] = None
    completion_tokens: Optional[int] = None
    reasoning_tokens: Optional[int] = None
    finish: Optional[str] = None
    error: Optional[str] = None


LITELLM_URL = "http://litellm.litellm-relay.svc.cluster.local:4000/v1/chat/completions"
LITELLM_MODEL = "gemma-4-31b-think"


def _requests_post(url, json, timeout, headers=None):   # imported lazily: only needed for real calls
    import requests
    return requests.post(url, json=json, timeout=timeout, headers=headers)


def _requests_post_stream(url, body, timeout, headers=None):
    """Stream an OpenAI-compatible chat completion over SSE so gateways with a short non-streaming
    response timeout (e.g. LiteLLM's 300 s non-stream cap vs stream_timeout=None) never drop long
    thinking completions with HTTP 408."""
    import requests
    sbody = dict(body, stream=True, stream_options={"include_usage": True})
    req_timeout = (min(30.0, float(timeout)), float(timeout))
    with requests.post(url, json=sbody, timeout=req_timeout, headers=headers, stream=True) as r:
        status = getattr(r, "status_code", 200)
        if status >= 400:
            text = getattr(r, "text", "") or ""
            raise _HTTPError(status, text if isinstance(text, str) else "")
        ctype = (r.headers.get("Content-Type") or "").lower()
        if "text/event-stream" not in ctype:
            return r.json()
        content_parts: List[str] = []
        reasoning_parts: List[str] = []
        finish_reason: Optional[str] = None
        usage: dict = {}
        for raw_line in r.iter_lines(decode_unicode=True):
            if not raw_line:
                continue
            line = raw_line.strip()
            if not line.startswith("data:"):
                continue
            payload = line[5:].strip()
            if not payload or payload == "[DONE]":
                continue
            try:
                chunk = json.loads(payload)
            except ValueError:
                continue
            if isinstance(chunk.get("error"), dict):
                msg = chunk["error"].get("message") or json.dumps(chunk["error"])
                code = chunk["error"].get("code")
                raise _HTTPError(int(code) if isinstance(code, int) and code >= 400 else 502, str(msg))
            if chunk.get("usage"):
                usage = chunk["usage"]
            choices = chunk.get("choices") or []
            if choices:
                c0 = choices[0]
                if c0.get("finish_reason") is not None:
                    finish_reason = c0.get("finish_reason")
                delta = c0.get("delta") or c0.get("message") or {}
                if delta.get("content"):
                    content_parts.append(delta["content"])
                rc = delta.get("reasoning") or delta.get("reasoning_content")
                if rc:
                    reasoning_parts.append(rc)
        return {
            "choices": [{
                "finish_reason": finish_reason,
                "message": {
                    "content": "".join(content_parts),
                    "reasoning": "".join(reasoning_parts),
                },
            }],
            "usage": usage,
        }


class _HTTPError(Exception):
    def __init__(self, status: int, text: str):
        super().__init__(f"HTTP {status}: {text[:300]}")
        self.status = status


class GemmaClient:
    """reasoning: how reasoning is switched on and off. "template" (Gemma on vLLM) passes
    chat_template_kwargs.enable_thinking; "effort" (gpt-oss) passes reasoning_effort high / low."""

    def __init__(self, url: str = URL, model: str = MODEL, timeout: float = 900, retries: int = 3,
                 backoff: float = 10.0, post: Callable = _requests_post, sleep: Callable = time.sleep,
                 reasoning: str = "template", api_key_file: Optional[str] = None, stream: bool = True):
        if reasoning not in ("template", "effort"):
            raise ValueError(f"reasoning must be 'template' or 'effort', not {reasoning!r}")
        self.url, self.model, self.timeout, self.reasoning = url, model, timeout, reasoning
        self.retries, self.backoff = max(1, retries), backoff
        self.post, self.sleep = post, sleep
        self.stream = bool(stream)
        self._key = ""
        if api_key_file:   # LiteLLM gateway: bearer key read from a file, never printed or logged
            from pathlib import Path
            p = Path(api_key_file).expanduser()
            if not p.exists():
                raise SystemExit(f"no API key file at {p}: put the key there (one line) and chmod 600 it")
            key = p.read_text(encoding="utf-8-sig").strip()
            if not key or not key.isprintable() or any(ch.isspace() for ch in key):
                raise SystemExit(f"the API key file {p} must hold one key on one line (no spaces or line breaks)")
            self._key = key

    def _clean(self, text: str) -> str:
        return text.replace(self._key, "<key>") if self._key else text

    def ask(self, messages: List[dict], think: bool, max_tokens: Optional[int] = None,
            temperature: Optional[float] = None, timeout: Optional[float] = None) -> LLMReply:
        """Never raises: on repeated failure the reply carries `error`. `timeout` (s) caps this call's
        read timeout, e.g. to the remaining wall-clock budget. A read timeout is not retried: resending
        the same request would take as long again."""
        read_timeout = self.timeout if timeout is None else max(1.0, min(self.timeout, timeout))
        body = {
            "model": self.model,
            "messages": messages,
            "max_tokens": max_tokens or (THINK_DEFAULTS if think else NO_THINK_DEFAULTS)["max_tokens"],
            "temperature": temperature if temperature is not None else (THINK_DEFAULTS if think else NO_THINK_DEFAULTS)["temperature"],
        }
        if self.reasoning == "effort":
            body["reasoning_effort"] = "high" if think else "low"
        else:
            body["chat_template_kwargs"] = {"enable_thinking": bool(think)}
        t = time.time()
        last = ""
        for attempt in range(1, self.retries + 1):
            try:
                hdrs = {"Authorization": f"Bearer {self._key}"} if self._key else None
                if self.stream and self.post is _requests_post:
                    out = _requests_post_stream(self.url, body, read_timeout, headers=hdrs)
                else:
                    if hdrs:
                        r = self.post(self.url, json=body, timeout=read_timeout, headers=hdrs)
                    else:
                        r = self.post(self.url, json=body, timeout=read_timeout)
                    status = getattr(r, "status_code", 200)
                    if status >= 400:
                        text = getattr(r, "text", "") or ""
                        raise _HTTPError(status, text if isinstance(text, str) else "")
                    out = r.json()
                choice = out["choices"][0]
                msg = choice.get("message") or {}
                usage = out.get("usage") or {}
                details = usage.get("completion_tokens_details") or {}
                return LLMReply(
                    answer=(msg.get("content") or "").strip(),
                    reasoning=msg.get("reasoning") or msg.get("reasoning_content") or "",
                    seconds=round(time.time() - t, 1),
                    prompt_tokens=usage.get("prompt_tokens"),
                    completion_tokens=usage.get("completion_tokens"),
                    reasoning_tokens=details.get("reasoning_tokens"),
                    finish=choice.get("finish_reason"),
                )
            except _HTTPError as e:
                last = str(e)
                if e.status < 500 and e.status not in (408, 429):   # 408/429 = gateway queue/rate limit: retry
                    break
            except Exception as e:   # connection errors, timeouts, malformed bodies
                last = f"{type(e).__name__}: {e}"
                if "Timeout" in type(e).__name__:
                    break
            if attempt < self.retries:
                self.sleep(self.backoff * attempt)
        return LLMReply(seconds=round(time.time() - t, 1), error=self._clean(last) or "unknown error")


def client_from_endpoint(path) -> GemmaClient:
    """The client for a model served by tools/panda_llm_server.py or an authenticated gateway, which writes
    {"url", "model", "reasoning"} (plus optional "api_key_file" and "timeout") to its endpoint file."""
    from pathlib import Path
    p = Path(path)
    if not p.exists():
        raise SystemExit(f"no endpoint file {p}: the model server is not running. Start it with "
                         f"python3 tools/panda_llm_server.py and wait until it writes this file.")
    d = json.loads(p.read_text(encoding="utf-8"))
    kw = {"url": d["url"], "model": d["model"], "reasoning": d.get("reasoning", "template"),
          "api_key_file": d.get("api_key_file")}
    if d.get("timeout") is not None:
        kw["timeout"] = float(d["timeout"])
    return GemmaClient(**kw)


CLAUDE_URL = "https://api.anthropic.com/v1/messages"
CLAUDE_API_VERSION = "2026-10-21"
# USD per million tokens: input, output, cache read, 5-minute cache write (Claude pricing page, 2026-12-10)
CLAUDE_PRICES = {
    "claude-fable-5-2": (8.0, 40.0, 0.20, 10.0),
    "claude-opus-5-5": (4.0, 20.0, 0.20, 5.0),
    "claude-sonnet-5-5": (2.0, 10.0, 0.10, 2.5),
    "claude-haiku-5-5": (0.10, 0.50, 0.01, 0.125),   # prompts up to 100k tokens
    "claude-opus-4-8": (5.0, 25.0, 0.50, 6.25),
    "claude-sonnet-4-6": (3.0, 15.0, 0.30, 3.75),
    "claude-opus-4-6": (5.0, 25.0, 0.50, 6.25),
    "claude-opus-4-5": (5.0, 25.0, 0.50, 6.25),
    "claude-sonnet-4-5": (3.0, 15.0, 0.30, 3.75),
}


def claude_cost_usd(model: str, usage: dict) -> float:
    """List-price cost of one Messages API call from its `usage` (output tokens include thinking)."""
    pin, pout, pread, pwrite = CLAUDE_PRICES[model]
    return ((usage.get("input_tokens") or 0) * pin + (usage.get("output_tokens") or 0) * pout
            + (usage.get("cache_read_input_tokens") or 0) * pread
            + (usage.get("cache_creation_input_tokens") or 0) * pwrite) / 1e6


class _UrllibResponse:
    def __init__(self, status: int, text: str):
        self.status_code, self.text = status, text

    def json(self):
        return json.loads(self.text)


def _requests_post_headers(url, json, timeout, headers):
    """requests when installed, else the standard library (machines without pip access)."""
    try:
        import requests
    except ImportError:
        return _urllib_post(url, json, timeout, headers)
    return requests.post(url, json=json, timeout=timeout, headers=headers)


def _urllib_post(url, body, timeout, headers):
    import urllib.error
    import urllib.request
    req = urllib.request.Request(url, data=json.dumps(body).encode("utf-8"), method="POST",
                                 headers=dict(headers, **{"User-Agent": "piezo-synth"}))
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return _UrllibResponse(r.status, r.read().decode("utf-8", errors="replace"))
    except urllib.error.HTTPError as e:
        return _UrllibResponse(e.code, e.read().decode("utf-8", errors="replace"))


class ClaudeClient:
    """Anthropic Messages API over plain HTTP (no SDK needed in the job image), with the same `ask` as
    GemmaClient. Adaptive thinking; `effort` sets its depth (think=False sends effort low, since newer
    models cannot switch thinking off). No sampling parameters: newer models reject them. The key is read
    from `key_file` and never printed. `max_cost_usd` stops further calls once the list-price cost of this
    client's calls reaches it."""

    def __init__(self, model: str, key_file, effort: str = "medium", max_tokens: int = 32000,
                 max_cost_usd: Optional[float] = None, timeout: float = 900, retries: int = 3,
                 backoff: float = 10.0, post: Callable = _requests_post_headers, sleep: Callable = time.sleep,
                 base_url: Optional[str] = None):
        """base_url: an Anthropic-format relay (POST <base_url>/v1/messages, Bearer auth) instead of
        api.anthropic.com. Costs are still computed at Anthropic list prices."""
        from pathlib import Path
        if model not in CLAUDE_PRICES:
            raise ValueError(f"unknown Claude model {model!r}; known: {', '.join(CLAUDE_PRICES)}")
        p = Path(key_file).expanduser()
        if not p.exists():
            raise SystemExit(f"no API key file at {p}: put the key there (one line) and chmod 600 it")
        self._key = p.read_text(encoding="utf-8").strip()
        self.model, self.effort, self.max_tokens, self.max_cost_usd = model, effort, max_tokens, max_cost_usd
        self.timeout, self.retries, self.backoff = timeout, max(1, retries), backoff
        self.post, self.sleep = post, sleep
        self.spent_usd = 0.0
        self.usage_log: List[dict] = []      # raw usage of every answered call (for budget analysis)
        self.url = base_url.rstrip("/") + "/v1/messages" if base_url else CLAUDE_URL
        self.bearer = bool(base_url)

    def _clean(self, text: str) -> str:
        return text.replace(self._key, "<key>") if self._key else text

    def ask(self, messages: List[dict], think: bool, max_tokens: Optional[int] = None,
            temperature: Optional[float] = None, timeout: Optional[float] = None) -> LLMReply:
        """Never raises. `temperature` is accepted for interface compatibility and ignored."""
        if self.max_cost_usd is not None and self.spent_usd >= self.max_cost_usd:
            return LLMReply(error=f"cost cap reached: {self.spent_usd:.2f} of {self.max_cost_usd:.2f} USD spent")
        system = "\n\n".join(m["content"] for m in messages if m["role"] == "system")
        body = {"model": self.model, "max_tokens": max_tokens or self.max_tokens,
                "messages": [{"role": m["role"], "content": m["content"]} for m in messages if m["role"] != "system"],
                "thinking": {"type": "adaptive"},
                "output_config": {"effort": self.effort if think else "low"}}
        if system:
            body["system"] = system
        headers = {"x-api-key": self._key, "anthropic-version": CLAUDE_API_VERSION, "content-type": "application/json"}
        if self.bearer:
            headers["Authorization"] = f"Bearer {self._key}"
        read_timeout = self.timeout if timeout is None else max(1.0, min(self.timeout, timeout))
        t = time.time()
        last = ""
        for attempt in range(1, self.retries + 1):
            try:
                r = self.post(self.url, json=body, timeout=read_timeout, headers=headers)
                status = getattr(r, "status_code", 200)
                if status >= 400:
                    text = getattr(r, "text", "") or ""
                    raise _HTTPError(status, text if isinstance(text, str) else "")
                out = r.json()
                usage = out.get("usage") or {}
                self.spent_usd += claude_cost_usd(self.model, usage)
                self.usage_log.append({k: usage.get(k) for k in ("input_tokens", "output_tokens",
                                                                 "cache_read_input_tokens", "cache_creation_input_tokens")}
                                      | {"think": think, "seconds": round(time.time() - t, 1)})
                answer = "".join(b.get("text", "") for b in out.get("content") or [] if b.get("type") == "text")
                stop = out.get("stop_reason")
                prompt = sum(usage.get(k) or 0 for k in ("input_tokens", "cache_read_input_tokens",
                                                          "cache_creation_input_tokens"))
                return LLMReply(answer=answer.strip(), seconds=round(time.time() - t, 1), prompt_tokens=prompt,
                                completion_tokens=usage.get("output_tokens"), finish=stop,
                                error="model declined the request (stop_reason refusal)" if stop == "refusal" else None)
            except _HTTPError as e:
                last = self._clean(str(e))
                if e.status < 500 and e.status != 429:
                    break
            except Exception as e:
                last = self._clean(f"{type(e).__name__}: {e}")
                if "Timeout" in type(e).__name__:
                    break
            if attempt < self.retries:
                self.sleep(self.backoff * attempt)
        return LLMReply(seconds=round(time.time() - t, 1), error=last or "unknown error")


class ScriptedLLM:
    """Returns pre-written replies in order (repeating the last). For tests and --fake dry runs."""

    def __init__(self, replies: list):
        self.replies = list(replies)
        self.received: List[List[dict]] = []
        self._i = 0

    def ask(self, messages: List[dict], think: bool, max_tokens: Optional[int] = None,
            temperature: Optional[float] = None, timeout: Optional[float] = None) -> LLMReply:
        self.received.append(list(messages))
        r = self.replies[min(self._i, len(self.replies) - 1)]
        self._i += 1
        if isinstance(r, LLMReply):
            return r
        return LLMReply(answer=str(r), seconds=0.0, prompt_tokens=100, completion_tokens=50,
                        reasoning_tokens=None, finish="stop")


def json_from(text: str) -> Optional[dict]:
    """The circuit JSON in a reply: a fenced ```json block first, else the first object containing
    "components", else the first JSON object. None if there is none."""
    if not text:
        return None
    for m in re.finditer(r"```(?:json)?\s*(\{.*?\})\s*```", text, re.S):
        try:
            d = json.loads(m.group(1))
            if isinstance(d, dict):
                return d
        except ValueError:
            pass
    dec = json.JSONDecoder()
    first = None
    for m in re.finditer(r"\{", text):
        try:
            d, _end = dec.raw_decode(text, m.start())
        except ValueError:
            continue
        if isinstance(d, dict):
            if "components" in d:
                return d
            if first is None:
                first = d
    return first


def _top_level_json(text: str) -> list:
    """Every top-level JSON value (object or array) in the text: fenced blocks first, then bare ones."""
    out = []
    for m in re.finditer(r"```(?:json)?\s*([\[{].*?[\]}])\s*```", text, re.S):
        try:
            out.append(json.loads(m.group(1)))
        except ValueError:
            pass
    dec = json.JSONDecoder()
    i = 0
    while i < len(text):
        m = re.compile(r"[\[{]").search(text, i)
        if not m:
            break
        try:
            d, end = dec.raw_decode(text, m.start())
        except ValueError:
            i = m.start() + 1
            continue
        out.append(d)
        i = end
    return out


def proposals_from(text: str) -> Optional[list]:
    """The proposed circuits in a reply: {"proposals": [...]}, a bare circuit object, or a list of them.
    None if the reply holds no such JSON."""
    if not text:
        return None
    values = _top_level_json(text)
    for v in values:
        if isinstance(v, dict) and isinstance(v.get("proposals"), list):
            return [x for x in v["proposals"] if isinstance(x, dict)]
    for v in values:
        if isinstance(v, list) and any(isinstance(x, dict) and "components" in x for x in v):
            return [x for x in v if isinstance(x, dict)]
    for v in values:
        if isinstance(v, dict) and "components" in v:
            return [v]
    return None

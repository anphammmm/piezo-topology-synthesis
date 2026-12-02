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


def _requests_post(url, json, timeout):   # imported lazily: only needed for real calls
    import requests
    return requests.post(url, json=json, timeout=timeout)


class _HTTPError(Exception):
    def __init__(self, status: int, text: str):
        super().__init__(f"HTTP {status}: {text[:300]}")
        self.status = status


class GemmaClient:
    """reasoning: how reasoning is switched on and off. "template" (Gemma on vLLM) passes
    chat_template_kwargs.enable_thinking; "effort" (gpt-oss) passes reasoning_effort high / low."""

    def __init__(self, url: str = URL, model: str = MODEL, timeout: float = 900, retries: int = 3,
                 backoff: float = 10.0, post: Callable = _requests_post, sleep: Callable = time.sleep,
                 reasoning: str = "template"):
        if reasoning not in ("template", "effort"):
            raise ValueError(f"reasoning must be 'template' or 'effort', not {reasoning!r}")
        self.url, self.model, self.timeout, self.reasoning = url, model, timeout, reasoning
        self.retries, self.backoff = max(1, retries), backoff
        self.post, self.sleep = post, sleep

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
                if e.status < 500 and e.status != 429:   # 429 = rate limited: worth waiting and retrying
                    break
            except Exception as e:   # connection errors, timeouts, malformed bodies
                last = f"{type(e).__name__}: {e}"
                if "Timeout" in type(e).__name__:
                    break
            if attempt < self.retries:
                self.sleep(self.backoff * attempt)
        return LLMReply(seconds=round(time.time() - t, 1), error=last or "unknown error")


def client_from_endpoint(path) -> GemmaClient:
    """The client for a model served by tools/panda_llm_server.py, which writes {"url", "model", "reasoning"}
    to its endpoint file once the server answers, and removes the file when the server stops."""
    from pathlib import Path
    p = Path(path)
    if not p.exists():
        raise SystemExit(f"no endpoint file {p}: the model server is not running. Start it with "
                         f"python3 tools/panda_llm_server.py and wait until it writes this file.")
    d = json.loads(p.read_text(encoding="utf-8"))
    return GemmaClient(url=d["url"], model=d["model"], reasoning=d.get("reasoning", "template"))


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

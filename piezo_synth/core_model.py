"""What the core model's training and evaluation need without torch: the dataset as token ids, a sampler that
masks every token the grammar forbids (AnalogToBi's grammar-guided decoding), and the sample metrics of the
proposal (validity, uniqueness, novelty, rediscovery of the held-out human circuits).

The model itself (core_train) is any function from a batch of token-id prefixes to next-token logits over
core_tokens.VOCAB; the sampler keeps all prefixes of a batch at one length."""
from __future__ import annotations

import json
import math
import random
from pathlib import Path
from typing import Callable, Dict, List, Optional, Sequence, Set, Tuple

from .circuit import CircuitError
from .core_canon import core_hash
from .core_grammar import DEFAULT_MAX_LEN, Grammar
from .core_tokens import BOS, EOS, TOKEN_ID, VOCAB, TokenError, decode
from .evo_arena import ClassLimits
from .evo_genome import structure_problems, validate_genome

MAX_LEN = DEFAULT_MAX_LEN      # tokens; the longest dataset sequence is about 205

Step = Callable[[List[List[int]]], List[List[float]]]


def to_ids(tokens: Sequence[str]) -> List[int]:
    return [TOKEN_ID[t] for t in tokens]


def to_tokens(ids: Sequence[int]) -> List[str]:
    return [VOCAB[i] for i in ids]


def load_split(data_dir: Path, split: str) -> List[List[int]]:
    """The token ids of every sequence of one split ("train" or "val") of a core_data folder."""
    out = []
    for line in (Path(data_dir) / "sequences.jsonl").read_text(encoding="utf-8").splitlines():
        r = json.loads(line)
        if r["split"] == split:
            out.append(to_ids(r["tokens"].split()))
    return out


def dataset_hashes(data_dir: Path) -> Tuple[Set[str], Dict[str, str]]:
    """Structure hashes of the training records, and name -> hash of the held-out circuits."""
    train, held = set(), {}
    for line in (Path(data_dir) / "genomes.jsonl").read_text(encoding="utf-8").splitlines():
        r = json.loads(line)
        if r["split"] == "train":
            train.add(r["hash"])
        elif r["split"] == "heldout":
            held[r["name"]] = r["hash"]
    return train, held


def _draw(logits: List[float], allowed: Set[str], rng: random.Random, temperature: float) -> str:
    toks = sorted(allowed, key=TOKEN_ID.__getitem__)
    xs = [logits[TOKEN_ID[t]] / temperature for t in toks]
    top = max(xs)
    ws = [math.exp(x - top) for x in xs]
    return rng.choices(toks, weights=ws)[0]


def sample_batch(step: Step, n: int, rng: random.Random, temperature: float = 1.0,
                 max_len: int = MAX_LEN, limits: Optional[ClassLimits] = None) -> List[Optional[List[str]]]:
    """n sequences from <bos> to <eos>, each token drawn from the model's distribution restricted to what the
    grammar allows next (and optional hardware ClassLimits). A sequence still open at max_len tokens is None."""
    grams = [Grammar(limits=limits, max_len=max_len) for _ in range(n)]
    seqs = [[BOS] for _ in range(n)]
    for g in grams:
        g.push(BOS)
    open_ = list(range(n))
    while open_:
        if len(seqs[open_[0]]) >= max_len:
            break
        logits = step([to_ids(seqs[i]) for i in open_])
        still = []
        for i, row in zip(open_, logits):
            allowed = grams[i].allowed()
            if not allowed:                      # cannot happen with the grammar's guarantees; keep it safe
                continue
            t = _draw(row, allowed, rng, temperature)
            grams[i].push(t)
            seqs[i].append(t)
            if t != EOS:
                still.append(i)
        open_ = still
    done = set(range(n)) - set(open_)
    return [seqs[i] if i in done and seqs[i][-1] == EOS else None for i in range(n)]


def sample_metrics(samples: Sequence[Optional[Sequence[str]]], train_hashes: Set[str],
                   heldout: Dict[str, str], limits=None) -> dict:
    """valid: share of samples that decode into a genome with no structure problem; unique and novel: share of the
    valid ones with a distinct structure, and with a structure not in training; unique_novel: share of distinct valid
    structures not in training; unique_novel_of_n: distinct novel valid structures per total sample n (exposes mode
    collapse onto a single novel circuit); rediscovered: held-out circuits sampled; in_class: share of the valid ones
    within the arena class limits (when given)."""
    hashes, n_class = [], 0
    for s in samples:
        if s is None:
            continue
        try:
            g = decode(list(s))
        except (TokenError, CircuitError, ValueError, KeyError, IndexError):
            continue
        if structure_problems(g):
            continue
        hashes.append(core_hash(g))
        if limits is not None and not validate_genome(g, limits):
            n_class += 1
    n, v = len(samples), len(hashes)
    uniq = set(hashes)
    u = len(uniq)
    n_uniq_novel = len(uniq - train_hashes)
    out = {"n": n, "valid": v / n if n else 0.0, "unique": u / v if v else 0.0,
           "novel": sum(h not in train_hashes for h in hashes) / v if v else 0.0,
           "unique_novel": n_uniq_novel / u if u else 0.0,
           "unique_novel_of_n": n_uniq_novel / n if n else 0.0,
           "rediscovered": sorted(k for k, h in heldout.items() if h in uniq)}
    if limits is not None:
        out["in_class"] = n_class / v if v else 0.0
    return out

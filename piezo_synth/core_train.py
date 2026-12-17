"""Option B of the trained core model proposal: a small GPT decoder trained from scratch on the core_data
sequences (AnalogGenie's recipe: next-token loss on augmented Eulerian walks), then sampled with the grammar mask
and scored by core_model.sample_metrics.

    python3 -u -m piezo_synth.core_train --data runs/core_data/v5 --out runs/core_model/b0

The default size (6 layers, d_model 384, about 11M parameters) trains on CPU. On Panda run it as a job on an
image that has torch, without a GPU:
    python3 tools/panda_submit.py --name core-b0 --image datascience-gpu -- \\
        "python3 -u -m piezo_synth.core_train --data runs/core_data/v5 --out runs/core_model/b0"
(panda_submit always asks for gpus=0). torch is imported inside functions only, so the rest of the package and
the notebook run without it.
Writes config.json, log.jsonl (one line per epoch: train and val loss, seconds), model.pt (the epoch with the
lowest val loss), samples.jsonl (the sampled sequences, null for one that did not finish) and metrics.json."""
from __future__ import annotations

import argparse
import json
import math
import random
import sys
import time
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple

from .core_model import MAX_LEN, dataset_hashes, sample_batch, sample_metrics, to_ids
from .core_tokens import PAD, TOKEN_ID, VOCAB

PAD_ID = TOKEN_ID[PAD]
REWARD_MODES = ("none", "exp", "linear")
DEVICES = ("auto", "cpu", "cuda")
_SEED_SOURCES = frozenset({"human", "literature"})


def resolve_device(device: str = "auto", cuda_available: Optional[bool] = None) -> str:
    """Resolve --device {auto,cpu,cuda} to a concrete torch device name ('cuda' or 'cpu')."""
    if device not in DEVICES:
        raise ValueError(f"unknown device {device!r}; choose from {', '.join(DEVICES)}")
    if device == "auto":
        if cuda_available is None:
            import torch
            cuda_available = torch.cuda.is_available()
        return "cuda" if cuda_available else "cpu"
    return device


@dataclass
class ModelConfig:
    vocab: int = len(VOCAB)
    ctx: int = MAX_LEN
    d_model: int = 384
    n_layer: int = 6
    n_head: int = 6
    dropout: float = 0.1


def build_model(cfg: ModelConfig):
    """A pre-LayerNorm GPT decoder with learned positions and tied input/output embeddings."""
    import torch
    from torch import nn
    from torch.nn import functional as F

    class Block(nn.Module):
        def __init__(self):
            super().__init__()
            d = cfg.d_model
            self.ln1, self.ln2 = nn.LayerNorm(d), nn.LayerNorm(d)
            self.qkv, self.proj = nn.Linear(d, 3 * d), nn.Linear(d, d)
            self.mlp = nn.Sequential(nn.Linear(d, 4 * d), nn.GELU(), nn.Linear(4 * d, d), nn.Dropout(cfg.dropout))
            self.drop = nn.Dropout(cfg.dropout)

        def forward(self, x):
            b, t, c = x.shape
            h = cfg.n_head
            q, k, v = (z.view(b, t, h, c // h).transpose(1, 2) for z in self.qkv(self.ln1(x)).split(c, dim=2))
            y = F.scaled_dot_product_attention(q, k, v, is_causal=True,
                                               dropout_p=cfg.dropout if self.training else 0.0)
            x = x + self.drop(self.proj(y.transpose(1, 2).reshape(b, t, c)))
            return x + self.mlp(self.ln2(x))

    class GPT(nn.Module):
        def __init__(self):
            super().__init__()
            self.cfg = cfg
            self.tok = nn.Embedding(cfg.vocab, cfg.d_model)
            self.pos = nn.Embedding(cfg.ctx, cfg.d_model)
            self.drop = nn.Dropout(cfg.dropout)
            self.blocks = nn.ModuleList(Block() for _ in range(cfg.n_layer))
            self.ln = nn.LayerNorm(cfg.d_model)
            self.head = nn.Linear(cfg.d_model, cfg.vocab, bias=False)
            self.head.weight = self.tok.weight
            for m in self.modules():
                if isinstance(m, (nn.Linear, nn.Embedding)):
                    nn.init.normal_(m.weight, 0.0, 0.02)
                if isinstance(m, nn.Linear) and m.bias is not None:
                    nn.init.zeros_(m.bias)

        def forward(self, idx):
            t = idx.shape[1]
            x = self.drop(self.tok(idx) + self.pos(torch.arange(t, device=idx.device)))
            for blk in self.blocks:
                x = blk(x)
            return self.head(self.ln(x))

    if cfg.d_model % cfg.n_head:
        raise ValueError(f"d_model {cfg.d_model} is not a multiple of n_head {cfg.n_head}")
    return GPT()


def load_model(path: Path):
    import torch
    ck = torch.load(Path(path), map_location="cpu", weights_only=True)
    m = build_model(ModelConfig(**ck["config"]))
    m.load_state_dict(ck["state"])
    return m


def step_fn(model):
    """The sampler's view of the model: next-token logits for a batch of equal-length prefixes."""
    import torch
    dev = next(model.parameters()).device

    def step(prefixes: List[List[int]]) -> List[List[float]]:
        with torch.no_grad():
            return model(torch.tensor(prefixes, dtype=torch.long, device=dev))[:, -1, :].tolist()
    return step


def sequence_weight(g_net: Optional[float], ok: Optional[bool], mode: str = "none",
                    temp: float = 2.0, max_weight: float = 100.0,
                    unlabeled_weight: float = 1.0, failed_weight: float = 0.0) -> float:
    """Per-sequence loss weight for Reward-Weighted Regression / Expert Iteration."""
    if mode not in REWARD_MODES:
        raise ValueError(f"unknown reward_weight mode {mode!r}; choose from {', '.join(REWARD_MODES)}")
    if mode == "none":
        return 1.0
    if temp <= 0 or not math.isfinite(temp):
        raise ValueError(f"reward_temp must be a positive finite number, got {temp}")
    if max_weight <= 0 or not math.isfinite(max_weight):
        raise ValueError(f"reward_max must be a positive finite number, got {max_weight}")
    if ok is False:
        return failed_weight
    if g_net is None or not isinstance(g_net, (int, float)) or isinstance(g_net, bool) or not math.isfinite(g_net):
        return min(unlabeled_weight, max_weight)
    if mode == "exp":
        z = min(max(float(g_net) / temp, -20.0), 20.0)
        return min(math.exp(z), max_weight)
    return min(1.0 + max(0.0, float(g_net)), max_weight)


def normalize_weights(seqs: Sequence[Sequence[int]], weights: Sequence[float]) -> List[float]:
    """Scale positive weights so the token-weighted mean equals 1.0 (preserving relative ratios at any batch size)."""
    if not seqs:
        return []
    toks = [max(len(s) - 1, 1) for s in seqs]
    tot_tok = sum(toks)
    tot_w = sum(w * t for w, t in zip(weights, toks))
    if tot_w <= 0.0:
        raise ValueError("sequence weights must sum to a positive value")
    scale = tot_tok / tot_w
    return [w * scale for w in weights]


def _genome_meta(data_dir: Path) -> Dict[str, dict]:
    f = Path(data_dir) / "genomes.jsonl"
    if not f.exists():
        return {}
    out: Dict[str, dict] = {}
    for line in f.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        r = json.loads(line)
        if "key" in r:
            out[r["key"]] = r
    return out


def load_weighted_split(data_dir: Path, split: str, ctx: int = MAX_LEN,
                        min_g: Optional[float] = None, keep_seeds: bool = False,
                        reward_weight: str = "none", reward_temp: float = 2.0,
                        reward_max: float = 100.0,
                        stats: Optional[dict] = None) -> Tuple[List[List[int]], List[float]]:
    """Load token-id sequences and normalized per-sequence weights for one split, applying optional min_g filtering
    and reward weighting. Falls back to genomes.jsonl metadata on legacy datasets. When stats dict is provided,
    records dropped_too_long, dropped_filtered, and kept counts."""
    if reward_weight not in REWARD_MODES:
        raise ValueError(f"unknown reward_weight mode {reward_weight!r}; choose from {', '.join(REWARD_MODES)}")
    if reward_weight != "none" and (reward_temp <= 0 or not math.isfinite(reward_temp)):
        raise ValueError(f"reward_temp must be a positive finite number, got {reward_temp}")
    meta: Optional[Dict[str, dict]] = None
    seqs: List[List[int]] = []
    raw_w: List[float] = []
    dropped_too_long = 0
    dropped_filtered = 0
    for line in (Path(data_dir) / "sequences.jsonl").read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        r = json.loads(line)
        if r["split"] != split:
            continue
        ids = to_ids(r["tokens"].split())
        if len(ids) > ctx:
            dropped_too_long += 1
            continue
        if "g_net" in r and "ok" in r:
            g_net, ok, source = r.get("g_net"), r.get("ok"), r.get("source")
        else:
            if meta is None:
                meta = _genome_meta(Path(data_dir))
            gm = meta.get(r.get("key"), {})
            g_net = r.get("g_net", gm.get("g_net"))
            source = r.get("source", gm.get("source"))
            if "ok" in r:
                ok = r["ok"]
            elif "ok" in gm:
                ok = gm["ok"]
            elif source in ("failure", "synthetic", "archive", "island") and g_net is None:
                ok = False
            elif g_net is not None:
                ok = True
            else:
                ok = None
        if min_g is not None:
            if ok is False:
                dropped_filtered += 1
                continue
            is_seed = keep_seeds and source in _SEED_SOURCES and (ok is True or (g_net is None and ok is None))
            if not is_seed and (g_net is None or not isinstance(g_net, (int, float))
                                or isinstance(g_net, bool) or not math.isfinite(g_net) or g_net < min_g):
                dropped_filtered += 1
                continue
        w = sequence_weight(g_net, ok, reward_weight, temp=reward_temp, max_weight=reward_max)
        if reward_weight != "none" and w <= 0.0:
            dropped_filtered += 1
            continue
        seqs.append(ids)
        raw_w.append(w)
    if stats is not None:
        stats["dropped_too_long"] = dropped_too_long
        stats["dropped_filtered"] = dropped_filtered
        stats["kept"] = len(seqs)
    if not seqs:
        return [], []
    if reward_weight == "none":
        return seqs, [1.0] * len(seqs)
    return seqs, normalize_weights(seqs, raw_w)


def _bucket_indices(seqs: Sequence[Sequence[int]], size: int, rng: Optional[random.Random],
                    window_mult: int = 16) -> List[List[int]]:
    """Group sequence indices into length-bucketed batches to cut <pad> waste while shuffling batch order."""
    if not seqs:
        return []
    if rng is None:
        order = sorted(range(len(seqs)), key=lambda i: len(seqs[i]))
        return [order[k:k + size] for k in range(0, len(order), size)]
    order = list(range(len(seqs)))
    rng.shuffle(order)
    pool = max(size, size * window_mult)
    batches: List[List[int]] = []
    for p in range(0, len(order), pool):
        chunk = sorted(order[p:p + pool], key=lambda i: len(seqs[i]) + rng.uniform(0.0, 4.0))
        for k in range(0, len(chunk), size):
            batches.append(chunk[k:k + size])
    rng.shuffle(batches)
    return batches


def _batches(seqs: List[List[int]], size: int, rng: Optional[random.Random]):
    for idx in _bucket_indices(seqs, size, rng):
        yield [seqs[i] for i in idx]


def _weighted_batches(seqs: List[List[int]], weights: Sequence[float], size: int, rng: Optional[random.Random]):
    for idx in _bucket_indices(seqs, size, rng):
        yield [seqs[i] for i in idx], [weights[i] for i in idx]


def _loss(model, batch: List[List[int]], weights: Optional[Sequence[float]] = None):
    import torch
    from torch.nn import functional as F
    dev = next(model.parameters()).device
    t = max(len(s) for s in batch)
    x = torch.tensor([s + [PAD_ID] * (t - len(s)) for s in batch], dtype=torch.long, device=dev)
    logits = model(x[:, :-1])
    targets = x[:, 1:]
    if weights is None:
        return F.cross_entropy(logits.reshape(-1, logits.shape[-1]), targets.reshape(-1), ignore_index=PAD_ID)
    per_tok = F.cross_entropy(logits.reshape(-1, logits.shape[-1]), targets.reshape(-1),
                              ignore_index=PAD_ID, reduction="none").view_as(targets)
    mask = (targets != PAD_ID).to(per_tok.dtype)
    w = torch.tensor(list(weights), dtype=per_tok.dtype, device=per_tok.device).unsqueeze(1) * mask
    return (per_tok * w).sum() / mask.sum().clamp_min(1.0)


def _mean_loss(model, seqs: List[List[int]], size: int, weights: Optional[Sequence[float]] = None) -> float:
    import torch
    model.eval()
    tot, n = 0.0, 0.0
    with torch.no_grad():
        if weights is None:
            for b in _batches(seqs, size, None):
                k = sum(len(s) - 1 for s in b)
                tot += _loss(model, b).item() * k
                n += k
        else:
            for bs, bw in _weighted_batches(seqs, weights, size, None):
                k = sum(len(s) - 1 for s in bs)
                tot += _loss(model, bs, bw).item() * k
                n += sum(w * (len(s) - 1) for s, w in zip(bs, bw))
    return tot / max(n, 1e-12)


def train(data: Path, out: Path, cfg: ModelConfig, epochs: int, batch: int, lr: float, seed: int, threads: int,
          max_minutes: Optional[float], n_samples: int, temperature: float, arena_id: Optional[str],
          min_g: Optional[float] = None, keep_seeds: bool = False,
          reward_weight: str = "none", reward_temp: float = 2.0,
          reward_max: float = 100.0, device: str = "auto", enforce_class: bool = False) -> dict:
    import torch
    dev_str = resolve_device(device)
    dev = torch.device(dev_str)
    torch.manual_seed(seed)
    torch.set_num_threads(max(1, threads))
    out.mkdir(parents=True, exist_ok=True)
    tr_stats: Dict[str, int] = {}
    va_stats: Dict[str, int] = {}
    tr, tr_w = load_weighted_split(data, "train", ctx=cfg.ctx, min_g=min_g, keep_seeds=keep_seeds,
                                   reward_weight=reward_weight, reward_temp=reward_temp, reward_max=reward_max,
                                   stats=tr_stats)
    if not tr:
        raise ValueError(f"no training sequences left after filtering (min_g={min_g}, reward_weight={reward_weight})")
    va, va_w = load_weighted_split(data, "val", ctx=cfg.ctx, min_g=min_g, keep_seeds=keep_seeds,
                                   reward_weight=reward_weight, reward_temp=reward_temp, reward_max=reward_max,
                                   stats=va_stats)
    if tr_stats.get("dropped_too_long", 0) or va_stats.get("dropped_too_long", 0):
        print(f"[train] dropped {tr_stats.get('dropped_too_long', 0)} train and "
              f"{va_stats.get('dropped_too_long', 0)} val sequences exceeding ctx={cfg.ctx}", flush=True)
    if not va:
        va, va_w = tr, tr_w
    use_weights = reward_weight != "none"
    model = build_model(cfg).to(dev)
    n_params = sum(p.numel() for p in model.parameters())
    (out / "config.json").write_text(json.dumps({"model": asdict(cfg), "data": str(data), "epochs": epochs,
                                                 "batch": batch, "lr": lr, "seed": seed, "params": n_params,
                                                 "device": dev_str, "enforce_class": enforce_class,
                                                 "train_sequences": len(tr), "val_sequences": len(va),
                                                 "dropped_too_long": {"train": tr_stats.get("dropped_too_long", 0),
                                                                      "val": va_stats.get("dropped_too_long", 0)},
                                                 "min_g": min_g, "keep_seeds": keep_seeds,
                                                 "reward_weight": reward_weight, "reward_temp": reward_temp,
                                                 "reward_max": reward_max}, indent=1),
                                     encoding="utf-8")
    opt = torch.optim.AdamW(model.parameters(), lr=lr, betas=(0.9, 0.95), weight_decay=0.1)
    total = max(1, epochs * math.ceil(len(tr) / batch))
    warm = max(1, min(200, total // 10))
    sched = torch.optim.lr_scheduler.LambdaLR(
        opt, lambda s: min(1.0, (s + 1) / warm) * (0.1 + 0.45 * (1 + math.cos(math.pi * min(s, total) / total))))
    print(f"[train] {n_params / 1e6:.2f}M parameters on {dev_str}; {len(tr)} train and {len(va)} val sequences; "
          f"{total} steps{f'; min_g={min_g}' if min_g is not None else ''}"
          f"{f'; reward={reward_weight}(T={reward_temp})' if use_weights else ''}",
          flush=True)
    best, t0, log_f = math.inf, time.time(), out / "log.jsonl"
    log_f.write_text("", encoding="utf-8")
    for ep in range(epochs):
        model.train()
        tot, n = 0.0, 0.0
        if use_weights:
            for bs, bw in _weighted_batches(tr, tr_w, batch, random.Random(seed * 1000 + ep)):
                loss = _loss(model, bs, bw)
                opt.zero_grad(set_to_none=True)
                loss.backward()
                torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
                opt.step()
                sched.step()
                k = sum(len(s) - 1 for s in bs)
                tot += loss.item() * k
                n += sum(w * (len(s) - 1) for s, w in zip(bs, bw))
            val = _mean_loss(model, va, batch, va_w)
        else:
            for b in _batches(tr, batch, random.Random(seed * 1000 + ep)):
                loss = _loss(model, b)
                opt.zero_grad(set_to_none=True)
                loss.backward()
                torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
                opt.step()
                sched.step()
                tot += loss.item() * len(b)
                n += len(b)
            val = _mean_loss(model, va, batch)
        row = {"epoch": ep + 1, "train_loss": tot / max(n, 1e-12), "val_loss": val,
               "seconds": round(time.time() - t0, 1)}
        with log_f.open("a", encoding="utf-8") as f:
            f.write(json.dumps(row) + "\n")
        print(f"[train] epoch {ep + 1}/{epochs}: train {row['train_loss']:.4f}, val {val:.4f}, {row['seconds']} s",
              flush=True)
        if val < best:
            best = val
            cpu_state = {k: v.detach().cpu() for k, v in model.state_dict().items()}
            torch.save({"config": asdict(cfg), "state": cpu_state}, out / "model.pt")
        if max_minutes and time.time() - t0 > max_minutes * 60:
            print(f"[train] stopping after {ep + 1} epochs: --max-minutes {max_minutes}", flush=True)
            break
    limits = None
    if arena_id:
        from .evo_arena import arena
        limits = arena(arena_id).limits
    model = load_model(out / "model.pt").to(dev).eval()
    rng, samples = random.Random(seed), []
    sample_limits = limits if enforce_class else None
    while len(samples) < n_samples:
        samples += sample_batch(step_fn(model), min(64, n_samples - len(samples)), rng, temperature, cfg.ctx,
                                limits=sample_limits)
    (out / "samples.jsonl").write_text("".join(json.dumps(None if s is None else " ".join(s)) + "\n"
                                               for s in samples), encoding="utf-8")
    train_h, held = dataset_hashes(data)
    m = dict(sample_metrics(samples, train_h, held, limits), best_val_loss=best, params=n_params,
             epochs_run=len(log_f.read_text(encoding="utf-8").splitlines()), temperature=temperature,
             seconds=round(time.time() - t0, 1))
    (out / "metrics.json").write_text(json.dumps(m, indent=1), encoding="utf-8")
    print(f"[done] val loss {best:.4f}; samples valid {m['valid']:.2f}, unique {m['unique']:.2f}, novel "
          f"{m['novel']:.2f}, unique_novel_of_n {m['unique_novel_of_n']:.2f}, rediscovered {m['rediscovered']}",
          flush=True)
    return m


def _parse_args(argv: Optional[Sequence[str]] = None) -> argparse.Namespace:
    ap = argparse.ArgumentParser(prog="piezo_synth.core_train")
    ap.add_argument("--data", required=True, help="a core_data output folder")
    ap.add_argument("--out", required=True)
    ap.add_argument("--d-model", type=int, default=384)
    ap.add_argument("--layers", type=int, default=6)
    ap.add_argument("--heads", type=int, default=6)
    ap.add_argument("--dropout", type=float, default=0.1)
    ap.add_argument("--epochs", type=int, default=20)
    ap.add_argument("--batch", type=int, default=64)
    ap.add_argument("--lr", type=float, default=3e-4)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--threads", type=int, default=8, help="torch CPU threads (the job's --cpus)")
    ap.add_argument("--device", default="auto", choices=DEVICES,
                    help="torch device: auto (cuda if available else cpu), cpu, or cuda")
    ap.add_argument("--max-minutes", type=float, default=None, help="stop training after so long, then sample")
    ap.add_argument("--samples", type=int, default=256)
    ap.add_argument("--temperature", type=float, default=1.0)
    ap.add_argument("--arena", default="yue2024_sshi", help="class limits for the in_class metric ('' for none)")
    ap.add_argument("--enforce-class", action="store_true",
                    help="constrain sampling grammar with --arena ClassLimits so sampled circuits stay in-class")
    ap.add_argument("--min-g", type=float, default=None,
                    help="train only on sequences with ok!=False and finite g_net >= MIN_G")
    ap.add_argument("--keep-seeds", action="store_true",
                    help="when --min-g is set, also retain verified (ok=True) and unsimulated human/literature seed sequences")
    ap.add_argument("--reward-weight", nargs="?", const="exp", default="none", choices=REWARD_MODES,
                    help="per-sequence RWR loss weighting: none, exp (exp(g_net/temp)), or linear (1+max(0,g_net)); "
                         "passing --reward-weight without a value selects exp")
    ap.add_argument("--reward-temp", type=float, default=2.0,
                    help="temperature for --reward-weight exp (default 2.0)")
    ap.add_argument("--reward-max", type=float, default=100.0,
                    help="upper clip on raw per-sequence reward weight (default 100.0)")
    return ap.parse_args(argv)


def main(argv: Optional[Sequence[str]] = None) -> int:
    a = _parse_args(argv)
    cfg = ModelConfig(d_model=a.d_model, n_layer=a.layers, n_head=a.heads, dropout=a.dropout)
    train(Path(a.data), Path(a.out), cfg, a.epochs, a.batch, a.lr, a.seed, a.threads, a.max_minutes, a.samples,
          a.temperature, a.arena or None, min_g=a.min_g, keep_seeds=a.keep_seeds,
          reward_weight=a.reward_weight, reward_temp=a.reward_temp, reward_max=a.reward_max,
          device=a.device, enforce_class=a.enforce_class)
    return 0


if __name__ == "__main__":
    sys.exit(main())

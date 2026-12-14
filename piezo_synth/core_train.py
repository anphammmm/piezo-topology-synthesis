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
from typing import List, Optional, Sequence

from .core_model import MAX_LEN, dataset_hashes, load_split, sample_batch, sample_metrics, to_ids
from .core_tokens import PAD, TOKEN_ID, VOCAB

PAD_ID = TOKEN_ID[PAD]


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

    def step(prefixes: List[List[int]]) -> List[List[float]]:
        with torch.no_grad():
            return model(torch.tensor(prefixes, dtype=torch.long))[:, -1, :].tolist()
    return step


def _batches(seqs: List[List[int]], size: int, rng: Optional[random.Random]):
    order = list(range(len(seqs)))
    if rng is not None:
        rng.shuffle(order)
    for k in range(0, len(order), size):
        yield [seqs[i] for i in order[k:k + size]]


def _loss(model, batch: List[List[int]]):
    import torch
    from torch.nn import functional as F
    t = max(len(s) for s in batch)
    x = torch.tensor([s + [PAD_ID] * (t - len(s)) for s in batch], dtype=torch.long)
    logits = model(x[:, :-1])
    return F.cross_entropy(logits.reshape(-1, logits.shape[-1]), x[:, 1:].reshape(-1), ignore_index=PAD_ID)


def _mean_loss(model, seqs: List[List[int]], size: int) -> float:
    import torch
    model.eval()
    tot, n = 0.0, 0
    with torch.no_grad():
        for b in _batches(seqs, size, None):
            k = sum(len(s) - 1 for s in b)
            tot += _loss(model, b).item() * k
            n += k
    return tot / max(n, 1)


def train(data: Path, out: Path, cfg: ModelConfig, epochs: int, batch: int, lr: float, seed: int, threads: int,
          max_minutes: Optional[float], n_samples: int, temperature: float, arena_id: Optional[str]) -> dict:
    import torch
    torch.manual_seed(seed)
    torch.set_num_threads(max(1, threads))
    out.mkdir(parents=True, exist_ok=True)
    tr = [s for s in load_split(data, "train") if len(s) <= cfg.ctx]
    va = [s for s in load_split(data, "val") if len(s) <= cfg.ctx] or tr
    model = build_model(cfg)
    n_params = sum(p.numel() for p in model.parameters())
    (out / "config.json").write_text(json.dumps({"model": asdict(cfg), "data": str(data), "epochs": epochs,
                                                 "batch": batch, "lr": lr, "seed": seed, "params": n_params,
                                                 "train_sequences": len(tr), "val_sequences": len(va)}, indent=1),
                                     encoding="utf-8")
    opt = torch.optim.AdamW(model.parameters(), lr=lr, betas=(0.9, 0.95), weight_decay=0.1)
    total = max(1, epochs * math.ceil(len(tr) / batch))
    warm = max(1, min(200, total // 10))
    sched = torch.optim.lr_scheduler.LambdaLR(
        opt, lambda s: min(1.0, (s + 1) / warm) * (0.1 + 0.45 * (1 + math.cos(math.pi * min(s, total) / total))))
    print(f"[train] {n_params / 1e6:.2f}M parameters; {len(tr)} train and {len(va)} val sequences; {total} steps",
          flush=True)
    best, t0, log_f = math.inf, time.time(), out / "log.jsonl"
    log_f.write_text("", encoding="utf-8")
    for ep in range(epochs):
        model.train()
        tot, n = 0.0, 0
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
        row = {"epoch": ep + 1, "train_loss": tot / max(n, 1), "val_loss": val, "seconds": round(time.time() - t0, 1)}
        with log_f.open("a", encoding="utf-8") as f:
            f.write(json.dumps(row) + "\n")
        print(f"[train] epoch {ep + 1}/{epochs}: train {row['train_loss']:.4f}, val {val:.4f}, {row['seconds']} s",
              flush=True)
        if val < best:
            best = val
            torch.save({"config": asdict(cfg), "state": model.state_dict()}, out / "model.pt")
        if max_minutes and time.time() - t0 > max_minutes * 60:
            print(f"[train] stopping after {ep + 1} epochs: --max-minutes {max_minutes}", flush=True)
            break
    model = load_model(out / "model.pt").eval()
    rng, samples = random.Random(seed), []
    while len(samples) < n_samples:
        samples += sample_batch(step_fn(model), min(64, n_samples - len(samples)), rng, temperature, cfg.ctx)
    (out / "samples.jsonl").write_text("".join(json.dumps(None if s is None else " ".join(s)) + "\n"
                                               for s in samples), encoding="utf-8")
    train_h, held = dataset_hashes(data)
    limits = None
    if arena_id:
        from .evo_arena import arena
        limits = arena(arena_id).limits
    m = dict(sample_metrics(samples, train_h, held, limits), best_val_loss=best, params=n_params,
             epochs_run=len(log_f.read_text(encoding="utf-8").splitlines()), temperature=temperature,
             seconds=round(time.time() - t0, 1))
    (out / "metrics.json").write_text(json.dumps(m, indent=1), encoding="utf-8")
    print(f"[done] val loss {best:.4f}; samples valid {m['valid']:.2f}, unique {m['unique']:.2f}, novel "
          f"{m['novel']:.2f}, rediscovered {m['rediscovered']}", flush=True)
    return m


def main(argv: Optional[Sequence[str]] = None) -> int:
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
    ap.add_argument("--max-minutes", type=float, default=None, help="stop training after so long, then sample")
    ap.add_argument("--samples", type=int, default=256)
    ap.add_argument("--temperature", type=float, default=1.0)
    ap.add_argument("--arena", default="yue2024_sshi", help="class limits for the in_class metric ('' for none)")
    a = ap.parse_args(argv)
    cfg = ModelConfig(d_model=a.d_model, n_layer=a.layers, n_head=a.heads, dropout=a.dropout)
    train(Path(a.data), Path(a.out), cfg, a.epochs, a.batch, a.lr, a.seed, a.threads, a.max_minutes, a.samples,
          a.temperature, a.arena or None)
    return 0


if __name__ == "__main__":
    sys.exit(main())

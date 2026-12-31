"""Minimal PyTorch benchmark: masked-bit reconstruction on the Q6 graph.

Install: pip install torch
Run from repository root:
  python -m neural_network.train_q6 --model anisotropic --epochs 300
  python -m neural_network.train_q6 --model isotropic --epochs 300

This is a finite-graph ML baseline, not a physical model or proof of utility.
"""
from __future__ import annotations

import argparse
import json
import random
from typing import Literal

try:
    import torch
    from torch import nn
    import torch.nn.functional as F
except ImportError as exc:  # pragma: no cover - depends on optional environment
    raise SystemExit("PyTorch is required: pip install torch") from exc

from neural_network.q6_geometry import (
    N_STATES, antipode, bits_of, edges, paired_golden_projection,
)

torch.set_num_threads(1)


def graph_tensors():
    src, dst, labels = [], [], []
    for edge in edges():
        src.extend((edge.source, edge.target))
        dst.extend((edge.target, edge.source))
        labels.extend((edge.bit_index, edge.bit_index))
    return (torch.tensor(src, dtype=torch.long),
            torch.tensor(dst, dtype=torch.long),
            torch.tensor(labels, dtype=torch.long))


def make_features(mask_indices: torch.Tensor):
    bits = torch.tensor([bits_of(s) for s in range(N_STATES)],
                        dtype=torch.float32)
    visible = bits.clone()
    visible[torch.arange(N_STATES), mask_indices] = 0.0
    mask = F.one_hot(mask_indices, num_classes=6).float()
    # Project only the observed bits: no target-bit leakage.
    coords = []
    for row in visible.tolist():
        p, w = paired_golden_projection(row)
        coords.append((*p, *w))
    coords_t = torch.tensor(coords, dtype=torch.float32)
    return torch.cat((visible, mask, coords_t), dim=1), bits


class MessageLayer(nn.Module):
    def __init__(self, width: int, anisotropic: bool):
        super().__init__()
        self.self_map = nn.Linear(width, width)
        self.anisotropic = anisotropic
        self.edge_maps = nn.Parameter(torch.empty(6 if anisotropic else 1,
                                                  width, width))
        nn.init.xavier_uniform_(self.edge_maps)

    def forward(self, x, src, dst, edge_axis):
        out = self.self_map(x)
        for axis in range(6):
            selected = edge_axis == axis
            s, d = src[selected], dst[selected]
            weight = self.edge_maps[axis if self.anisotropic else 0]
            messages = x[s] @ weight
            aggregate = torch.zeros_like(x)
            aggregate.index_add_(0, d, messages)
            degree = torch.zeros((x.shape[0], 1), dtype=x.dtype,
                                 device=x.device)
            degree.index_add_(0, d, torch.ones((d.numel(), 1),
                                               dtype=x.dtype, device=x.device))
            out = out + aggregate / degree.clamp_min(1.0)
        return F.relu(out)


class Q6Net(nn.Module):
    def __init__(self, anisotropic: bool, width: int = 64):
        super().__init__()
        self.input = nn.Linear(24, width)
        self.layer1 = MessageLayer(width, anisotropic)
        self.layer2 = MessageLayer(width, anisotropic)
        self.output = nn.Linear(width, 6)

    def forward(self, x, src, dst, edge_axis):
        h = F.relu(self.input(x))
        h = self.layer1(h, src, dst, edge_axis)
        h = self.layer2(h, src, dst, edge_axis)
        return self.output(h)


def orbit_split(seed: int = 17):
    # Split by antipodal pairs, not individual vertices.
    groups = sorted({min(s, antipode(s)) for s in range(N_STATES)})
    random.Random(seed).shuffle(groups)
    train, valid, test = groups[:20], groups[20:26], groups[26:]
    def expand(keys):
        return [s for s in range(N_STATES)
                if min(s, antipode(s)) in set(keys)]
    return tuple(torch.tensor(expand(k), dtype=torch.long)
                 for k in (train, valid, test))


def evaluate(model, indices, src, dst, axis):
    model.eval()
    with torch.no_grad():
        masks = torch.tensor([s % 6 for s in range(N_STATES)],
                             dtype=torch.long)
        x, target = make_features(masks)
        logits = model(x, src, dst, axis)
        rows = indices
        pred = (torch.sigmoid(logits[rows, masks[rows]]) >= 0.5).float()
        truth = target[rows, masks[rows]]
        return float((pred == truth).float().mean())


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", choices=("anisotropic", "isotropic"),
                        default="anisotropic")
    parser.add_argument("--epochs", type=int, default=300)
    parser.add_argument("--seed", type=int, default=17)
    parser.add_argument("--lr", type=float, default=1e-2)
    args = parser.parse_args()
    random.seed(args.seed)
    torch.manual_seed(args.seed)

    src, dst, axis = graph_tensors()
    train_idx, valid_idx, test_idx = orbit_split(args.seed)
    model = Q6Net(anisotropic=args.model == "anisotropic")
    optimizer = torch.optim.Adam(model.parameters(), lr=args.lr)
    best_valid, best_state = -1.0, None

    for epoch in range(args.epochs):
        masks = torch.tensor([(s + epoch) % 6 for s in range(N_STATES)],
                             dtype=torch.long)
        x, target = make_features(masks)
        model.train()
        optimizer.zero_grad()
        logits = model(x, src, dst, axis)
        selected = logits[train_idx, masks[train_idx]]
        labels = target[train_idx, masks[train_idx]]
        loss = F.binary_cross_entropy_with_logits(selected, labels)
        loss.backward()
        optimizer.step()

        valid = evaluate(model, valid_idx, src, dst, axis)
        if valid > best_valid:
            best_valid = valid
            best_state = {k: v.detach().clone()
                          for k, v in model.state_dict().items()}

    if best_state is not None:
        model.load_state_dict(best_state)
    result = {
        "model": args.model,
        "seed": args.seed,
        "epochs": args.epochs,
        "split": "antipodal_orbit",
        "train_nodes": int(train_idx.numel()),
        "validation_nodes": int(valid_idx.numel()),
        "test_nodes": int(test_idx.numel()),
        "best_validation_accuracy": best_valid,
        "test_accuracy": evaluate(model, test_idx, src, dst, axis),
        "status": "NUMERIC_SINGLE_SEED",
        "warning": "Compare multiple seeds and matched parameter counts before drawing conclusions.",
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

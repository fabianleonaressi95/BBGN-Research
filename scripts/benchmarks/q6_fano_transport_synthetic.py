"""Controlled synthetic denoising benchmark for the Q6/Fano transport block.

This is a discrete finite-graph sanity benchmark, not NN-BB-03 and not a
real-image/stereo evaluation. It compares models on identical generated
Q6 sections, train/test samples, noise, and seeds.
"""
from __future__ import annotations

import argparse
import json
import math
import statistics
from itertools import combinations

try:
    import torch
    from torch import nn
except ImportError as exc:
    raise SystemExit("PyTorch is required: pip install torch") from exc

from neural_network.q6_fano_transport import Q6FanoTransportBlock
from neural_network.q6_geometry import N_STATES, bits_of

torch.set_num_threads(1)
FEATURES = 14
NOISE_STD = 0.30
EPOCHS = 120
TRAIN_SAMPLES = 384
TEST_SAMPLES = 128
DEFAULT_SEEDS = (11, 23, 37, 41, 59)


def graph_neighbors():
    return torch.tensor(
        [[state ^ (1 << direction) for direction in range(6)]
         for state in range(N_STATES)],
        dtype=torch.long,
    )


def walsh_design():
    bits = torch.tensor([bits_of(s) for s in range(N_STATES)], dtype=torch.float32)
    subsets = [tuple(i for i in range(6) if (mask >> i) & 1)
               for mask in range(1 << 6) if mask.bit_count() <= 2]
    rows = []
    for subset in subsets:
        if subset:
            parity = bits[:, subset].sum(dim=-1)
            rows.append(1.0 - 2.0 * (parity.remainder(2)))
        else:
            rows.append(torch.ones(N_STATES))
    return torch.stack(rows, dim=0)


WALSH = walsh_design()
NEIGHBORS = graph_neighbors()


def make_dataset(seed: int, samples: int):
    generator = torch.Generator().manual_seed(seed)
    coefficients = torch.randn(samples, WALSH.shape[0], generator=generator)
    coefficients = coefficients / math.sqrt(WALSH.shape[0])
    scalar_field = coefficients @ WALSH
    fibre_vector = torch.randn(samples, FEATURES, generator=generator) / math.sqrt(FEATURES)
    clean = scalar_field.unsqueeze(-1) * fibre_vector.unsqueeze(1)
    noisy = clean + NOISE_STD * torch.randn(clean.shape, generator=generator)
    return noisy.float(), clean.float()


class IsotropicSmoother(nn.Module):
    """One-parameter shared six-direction graph smoother."""
    def __init__(self):
        super().__init__()
        self.alpha = nn.Parameter(torch.zeros(()))

    def forward(self, value):
        neighbors = value.index_select(-2, NEIGHBORS.reshape(-1)).reshape(
            *value.shape[:-2], N_STATES, 6, FEATURES
        )
        difference = (neighbors - value.unsqueeze(-2)).mean(dim=-2)
        return value + self.alpha * difference


class AnisotropicSmoother(nn.Module):
    """Six independent direction coefficients; same six-edge budget as Fano."""
    def __init__(self):
        super().__init__()
        self.alpha = nn.Parameter(torch.zeros(6))

    def forward(self, value):
        neighbors = value.index_select(-2, NEIGHBORS.reshape(-1)).reshape(
            *value.shape[:-2], N_STATES, 6, FEATURES
        )
        difference = neighbors - value.unsqueeze(-2)
        return value + (difference * self.alpha.view(1, 1, 6, 1)).sum(dim=-2)


def fit(model, inputs, targets):
    optimizer = torch.optim.Adam(model.parameters(), lr=0.03, weight_decay=1e-4)
    for _ in range(EPOCHS):
        optimizer.zero_grad()
        loss = (model(inputs) - targets).square().mean()
        loss.backward()
        optimizer.step()
    return model


def rmse(prediction, target):
    return float((prediction - target).square().mean().sqrt())


def run_seed(seed: int):
    train_x, train_y = make_dataset(seed, TRAIN_SAMPLES)
    test_x, test_y = make_dataset(seed + 10000, TEST_SAMPLES)
    constant = train_y.mean(dim=(0, 1), keepdim=True)
    scores = {
        "constant": rmse(constant.expand_as(test_y), test_y),
        "identity": rmse(test_x, test_y),
    }
    models = {
        "isotropic": IsotropicSmoother(),
        "anisotropic": AnisotropicSmoother(),
        "fano_transport": Q6FanoTransportBlock(),
    }
    parameter_counts = {}
    for name, model in models.items():
        torch.manual_seed(seed)
        fit(model, train_x, train_y)
        with torch.no_grad():
            scores[name] = rmse(model(test_x), test_y)
        parameter_counts[name] = sum(p.numel() for p in model.parameters())
    return {
        "seed": seed,
        "rmse": scores,
        "train_samples": TRAIN_SAMPLES,
        "test_samples": TEST_SAMPLES,
        "parameter_counts": parameter_counts,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--seeds", default=",".join(map(str, DEFAULT_SEEDS)))
    args = parser.parse_args()
    seeds = tuple(int(value) for value in args.seeds.split(",") if value.strip())
    if not seeds:
        raise SystemExit("at least one seed is required")
    results = [run_seed(seed) for seed in seeds]
    names = ("constant", "identity", "isotropic", "anisotropic", "fano_transport")
    summary = {}
    for name in names:
        values = [item["rmse"][name] for item in results]
        summary[name] = {
            "mean_rmse": statistics.mean(values),
            "sample_std_rmse": statistics.stdev(values) if len(values) > 1 else 0.0,
        }
    print(json.dumps({
        "benchmark": "Q6 synthetic smooth-section denoising",
        "status": "NUMERIC_SYNTHETIC_ONLY",
        "data": {
            "base_graph": "Q6, 64 states, six labelled edge directions",
            "target": "random degree<=2 Walsh field times iid Gaussian 14-fibre vector",
            "noise_std": NOISE_STD,
            "train_samples_per_seed": TRAIN_SAMPLES,
            "test_samples_per_seed": TEST_SAMPLES,
            "epochs": EPOCHS,
            "optimizer": "Adam(lr=0.03, weight_decay=1e-4), full batch",
            "seeds": seeds,
            "shared_split_and_samples": True,
        },
        "parameter_counts": results[0]["parameter_counts"],
        "summary": summary,
        "per_seed": results,
        "interpretation": (
            "Synthetic finite-graph denoising only. No claim about NN-BB-03, "
            "continuous coordinates, Middlebury, binocular stereo, or physical data."
        ),
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

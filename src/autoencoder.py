
"""Detector 2: autoencoder reconstruction error. Hide each class once."""

import argparse
import time
from pathlib import Path

import numpy as np
import pandas as pd
import torch
import torch.nn as nn
from sklearn.metrics import roc_auc_score


# Project paths
REPO = Path(__file__).resolve().parents[1]
DATA = REPO / "data" / "processed" / "ipac_64_split_v1.npz"

# Arguments
parser = argparse.ArgumentParser()
parser.add_argument(
    "--quick",
    action="store_true",
    help="Tiny test run; do not report these numbers"
)
args = parser.parse_args()

EPOCHS = 1 if args.quick else 5
BATCH = 128
MAX_TRAIN = 4000 if args.quick else None

OUT = REPO / "results" / "metrics" / (
    "autoencoder_recon_quick.csv"
    if args.quick
    else "autoencoder_recon.csv"
)


# Convolutional Autoencoder
class ConvAE(nn.Module):

    def __init__(self):
        super().__init__()

        self.enc = nn.Sequential(
            nn.Conv2d(1, 16, 3, stride=2, padding=1),
            nn.ReLU(),

            nn.Conv2d(16, 32, 3, stride=2, padding=1),
            nn.ReLU(),

            nn.Conv2d(32, 64, 3, stride=2, padding=1),
            nn.ReLU(),

            nn.Conv2d(64, 16, 3, stride=2, padding=1),
            nn.ReLU(),
        )

        self.dec = nn.Sequential(
            nn.ConvTranspose2d(16, 64, 4, stride=2, padding=1),
            nn.ReLU(),

            nn.ConvTranspose2d(64, 32, 4, stride=2, padding=1),
            nn.ReLU(),

            nn.ConvTranspose2d(32, 16, 4, stride=2, padding=1),
            nn.ReLU(),

            nn.ConvTranspose2d(16, 1, 4, stride=2, padding=1),
            nn.Sigmoid(),
        )

    def forward(self, x):
        return self.dec(self.enc(x))


# Convert images into PyTorch tensors
def to_tensor(X):
    return (
        torch.from_numpy(X)
        .float()
        .div(255.0)
        .unsqueeze(1)
    )


# Load processed dataset
d = np.load(DATA, allow_pickle=True)

classes = [str(c) for c in d["classes"]]

Xtr_all = d["X_train"]
ytr_all = d["y_train"]

Xte = to_tensor(d["X_test"])
yte = d["y_test"]


rows = []

# Hide one class at a time
for hold in range(len(classes)):

    torch.manual_seed(42 + hold)

    known = [
        c for c in range(len(classes))
        if c != hold
    ]

    # Train only on known classes
    Xk = to_tensor(
        Xtr_all[np.isin(ytr_all, known)]
    )

    if MAX_TRAIN:
        Xk = Xk[
            torch.randperm(len(Xk))[:MAX_TRAIN]
        ]

    model = ConvAE()

    opt = torch.optim.Adam(
        model.parameters(),
        lr=1e-3
    )

    loss_fn = nn.MSELoss()

    t0 = time.time()

    # Training
    for ep in range(EPOCHS):

        model.train()

        perm = torch.randperm(len(Xk))

        for i in range(0, len(perm), BATCH):

            batch = Xk[perm[i:i + BATCH]]

            opt.zero_grad()

            loss = loss_fn(
                model(batch),
                batch
            )

            loss.backward()
            opt.step()

        print(
            f"  hidden {classes[hold]} | "
            f"epoch {ep + 1}/{EPOCHS} | "
            f"last batch loss {loss.item():.4f}"
        )

    # Calculate reconstruction errors
    model.eval()

    with torch.no_grad():

        err = torch.cat([
            (
                (
                    model(Xte[i:i + 512])
                    - Xte[i:i + 512]
                ) ** 2
            ).mean((1, 2, 3))

            for i in range(0, len(Xte), 512)

        ]).numpy()

    # Evaluate novelty detection
    is_unknown = (yte == hold)

    auroc = roc_auc_score(
        is_unknown.astype(int),
        err
    )

    print(
        f"HIDDEN: {classes[hold]} | "
        f"AUROC {auroc:.3f} | "
        f"mean error known {err[~is_unknown].mean():.5f} "
        f"vs hidden {err[is_unknown].mean():.5f} | "
        f"{time.time() - t0:.0f}s"
    )

    rows.append({
        "hidden_class": classes[hold],
        "auroc": round(auroc, 4),
        "epochs": EPOCHS,
        "quick_run": args.quick
    })


# Save results
OUT.parent.mkdir(
    parents=True,
    exist_ok=True
)

pd.DataFrame(rows).to_csv(
    OUT,
    index=False
)

print("Saved:", OUT)

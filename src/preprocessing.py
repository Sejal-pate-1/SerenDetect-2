"""Build 64x64 arrays from the shared split file (splits/split_v1.csv)."""
from pathlib import Path
import numpy as np
import pandas as pd
import tifffile
from PIL import Image

REPO = Path(__file__).resolve().parents[1]
CLASS_ROOT = REPO / "data" / "raw" / "dryad_ipac" / "ipacdata_revised" / "classification"
SPLIT_CSV = REPO / "splits" / "split_v1.csv"
OUT_NPZ = REPO / "data" / "processed" / "ipac_64_split_v1.npz"
CANVAS, SIZE = 164, 64


def load_one(path):
    img = tifffile.imread(path)
    h, w = img.shape
    ph, pw = max(0, CANVAS - h), max(0, CANVAS - w)
    img = np.pad(img, ((ph // 2, ph - ph // 2), (pw // 2, pw - pw // 2)), mode="edge")
    img = img[:CANVAS, :CANVAS]
    small = Image.fromarray(img).resize((SIZE, SIZE), Image.BILINEAR)
    return np.array(small, dtype=np.uint8)


def build(split_csv=SPLIT_CSV, out_path=OUT_NPZ):
    df = pd.read_csv(split_csv)
    classes = df.sort_values("label")["class"].unique()
    out = {"classes": np.array(classes)}
    for split in ["train", "val", "test"]:
        part = df[df["split"] == split]
        X = np.stack([load_one(CLASS_ROOT / c / f)
                      for c, f in zip(part["class"], part["filename"])])
        out["X_" + split] = X
        out["y_" + split] = part["label"].to_numpy()
        print(split, X.shape, "counts per class:", np.bincount(out["y_" + split]))
    out_path.parent.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(out_path, **out)
    print("Saved:", out_path)


if __name__ == "__main__":
    build()
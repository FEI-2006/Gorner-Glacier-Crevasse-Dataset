"""Minimal loader for the Gorner Glacier Crevasse Boundary Dataset.

Usage:
    from gorner_dataset import GornerCrevasse
    train = GornerCrevasse("Gorner_Crevasse_Dataset", split="train")
    image, label = train[0]

Requires numpy, pandas and Pillow. The class implements __len__ and __getitem__,
so it can be passed directly to a PyTorch DataLoader (add your own transforms).
"""
from __future__ import annotations

from pathlib import Path
from typing import Callable, Iterable, Optional

import numpy as np
import pandas as pd
from PIL import Image


class GornerCrevasse:
    """Image/label pairs selected from metadata.csv.

    Args:
        root: folder that contains images/, labels/ and metadata.csv.
        split: "train", "val", "test" or None for all samples.
        years: optional iterable of catalog years, e.g. [2023].
        tiers: optional iterable of quality tiers, e.g. ["A", "B"].
        include_flips: keep the left-right flipped copies (suffix _hflip).
        transform: optional callable applied as transform(image, label).
    """

    def __init__(
        self,
        root: str | Path,
        split: Optional[str] = "train",
        years: Optional[Iterable[int]] = None,
        tiers: Optional[Iterable[str]] = None,
        include_flips: bool = True,
        transform: Optional[Callable] = None,
    ):
        self.root = Path(root)
        meta = pd.read_csv(self.root / "metadata.csv")
        if split is not None:
            if split not in {"train", "val", "test"}:
                raise ValueError("split must be 'train', 'val', 'test' or None")
            meta = meta[meta["split"] == split]
        if years is not None:
            meta = meta[meta["year"].isin(list(years))]
        if tiers is not None:
            meta = meta[meta["quality_tier"].isin(list(tiers))]
        if not include_flips:
            meta = meta[meta["flip"] == "none"]
        self.meta = meta.reset_index(drop=True)
        self.transform = transform

    def __len__(self) -> int:
        return len(self.meta)

    def __getitem__(self, index: int):
        row = self.meta.iloc[index]
        image = np.asarray(Image.open(self.root / row["image"]).convert("RGB"))
        label = np.asarray(Image.open(self.root / row["label"]))
        if self.transform is not None:
            return self.transform(image, label)
        return image, label


if __name__ == "__main__":
    import sys

    root = sys.argv[1] if len(sys.argv) > 1 else "Gorner_Crevasse_Dataset"
    for name in ("train", "val", "test"):
        ds = GornerCrevasse(root, split=name)
        print(f"{name}: {len(ds)} samples")
    image, label = GornerCrevasse(root, split="train")[0]
    print("image", image.shape, image.dtype, "label", label.shape, label.dtype, "values", np.unique(label))

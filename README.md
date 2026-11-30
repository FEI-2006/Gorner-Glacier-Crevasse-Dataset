# Gorner Glacier Crevasse Boundary Dataset

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24671735.svg)](https://doi.org/10.5281/zenodo.24671735)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)

A multi-year dataset of aerial orthophoto tiles and crevasse-boundary masks for Gorner Glacier (Gornergletscher, Valais, Switzerland), covering the SWISSIMAGE catalog years 2017, 2020 and 2023. It is intended for training and evaluating semantic segmentation models for crevasse mapping on mountain glaciers.

![Example tiles with crevasse boundary labels in red](assets/preview.jpg)

*Example tiles (left) with crevasse boundary labels shown in red (right). Imagery: SWISSIMAGE © swisstopo.*


## Download

The data are hosted on Zenodo: **https://doi.org/10.5281/zenodo.24671735**

Download `Gorner_Crevasse_Dataset_v1.1.zip` (3.18 GB) and extract it into a folder, for example `Gorner_Crevasse_Dataset`:

```
Gorner_Crevasse_Dataset/
├── images/        8,696 RGB orthophoto tiles, 512 × 512, 8-bit PNG
├── labels/        8,696 crevasse-boundary masks, 512 × 512, 8-bit PNG (1 = boundary, 0 = background)
├── metadata.csv   one row per sample
└── README.md
```

Each image has a label with the same file name. Label values are 0 and 1, so the masks look black in an ordinary image viewer; multiply by 255 to view them.

## Contents

| Year | Tiles | With horizontal flips |
|---|---|---|
| 2017 | 1,309 | 2,618 |
| 2020 | 1,404 | 2,808 |
| 2023 | 1,635 | 3,270 |
| **Total** | **4,348** | **8,696** |

- **Imagery:** SWISSIMAGE 10 cm aerial orthophotos (swisstopo), resampled to 0.2 m, CH1903+/LV95 (EPSG:2056). Years are SWISSIMAGE catalog years, not exact acquisition dates.
- **Area:** ice within the Swiss Glacier Inventory 2023 outline of Gorner Glacier (unit B56-07). Each tile has at least 80% valid glacier ice; pixels outside the glacier are black in the image and 0 in the label.
- **Labels:** visible crevasse boundaries (edges), not crevasse interiors.
- **Augmentation:** every tile has a left-right flipped copy (file name suffix `_hflip`).

## Metadata

`metadata.csv` has one row per sample. The main columns are:

| Column | Meaning |
|---|---|
| `sample_id` | file name without extension |
| `tile_id` | tile identifier shared by a tile and its flipped copy |
| `year` | SWISSIMAGE catalog year |
| `flip` | `none` or `hflip` |
| `split` | `train`, `val` or `test` |
| `quality_tier` | label quality tier: A (highest), B or C |
| `label_pixels` | number of boundary pixels in the label |
| `x_min_lv95`, `y_max_lv95` | upper-left corner of the tile (m, EPSG:2056) |
| `image`, `label` | relative paths |

Tier A contains 1,514 tiles, tier B 1,180 and tier C 1,654.

## Splits

Whole 1 km source tiles are assigned to one split, identically for all years and for each tile and its flipped copy, so that overlapping, neighbouring and flipped tiles never fall into different subsets.

| Split | Tiles | With flips |
|---|---|---|
| train | 3,412 | 6,824 |
| val | 314 | 628 |
| test | 622 | 1,244 |

For evaluation without augmentation, use only samples with `flip == "none"`.

## Usage

```python
from gorner_dataset import GornerCrevasse

train = GornerCrevasse("Gorner_Crevasse_Dataset", split="train")
test = GornerCrevasse("Gorner_Crevasse_Dataset", split="test", include_flips=False)
image, label = train[0]          # (512, 512, 3) uint8, (512, 512) uint8 with values 0/1
```

`gorner_dataset.py` needs only `numpy`, `pandas` and `Pillow`. It can be wrapped directly in a PyTorch `DataLoader`. Optional filters: `years=[2023]`, `tiers=["A", "B"]`.

## Georeferencing

A tile covers `x_min_lv95` to `x_min_lv95 + 102.4` m and `y_max_lv95 − 102.4` m to `y_max_lv95` (0.2 m pixels, 512 × 512). Flipped copies share the coordinates of their original tile but are mirrored left to right.

## License and attribution

- Labels, masks and metadata: [CC BY 4.0](LICENSE).
- Imagery: SWISSIMAGE © swisstopo, free geodata (OGD) of the Federal Office of Topography swisstopo. Reuse requires the source attribution "© swisstopo".
- Glacier outline: Swiss Glacier Inventory 2023 (GLAMOS), https://doi.org/10.18750/inventory.sgi2023.r2026.

## Citation

If you use this dataset, please cite:

```bibtex
@dataset{fei_2026_gorner_crevasse,
  author    = {Fei, Xiaoyan},
  title     = {Gorner Glacier Crevasse Boundary Dataset (2017, 2020, 2023)},
  year      = {2026},
  publisher = {Zenodo},
  version   = {v1.1},
  doi       = {10.5281/zenodo.24671735},
  url       = {https://doi.org/10.5281/zenodo.24671735}
}
```

Related code: https://github.com/FEI-2006/Mountain-Glacier-Crevasse

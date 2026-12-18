# Dataset Documentation

## 1. Dataset Overview

SerenDetect uses the **Intelligent Classification of Platelet Aggregates by Agonist Type (iPAC)** dataset for image classification and unseen-class detection experiments.

The dataset contains microscopic images of platelet aggregates under different agonist conditions.

## 2. Dataset Information

| Attribute     | Details                                                                            |
| ------------- | ---------------------------------------------------------------------------------- |
| Dataset       | iPAC                                                                               |
| Source        | Dryad                                                                              |
| DOI           | [https://doi.org/10.5061/dryad.fn2z34tpz](https://doi.org/10.5061/dryad.fn2z34tpz) |
| Original File | `ipacdata_revised.zip`                                                             |
| Format        | TIFF (`.tif`)                                                                      |
| License       | CC0 1.0 Universal                                                                  |

**Dataset:** [https://datadryad.org/dataset/doi:10.5061/dryad.fn2z34tpz](https://datadryad.org/dataset/doi:10.5061/dryad.fn2z34tpz)

## 3. Dataset Organization

The `classification/` directory contains five classes:

1. ADP
2. Collagen
3. control
4. TRAP6
5. U46619

The original archive also includes `mixedconc/` and `subject1/` to `subject4/`, which are not currently used in the experiments.

Exact image counts and image properties will be documented after dataset inspection.

## 4. Local Directory Structure

The original dataset is stored locally and excluded from GitHub because of its size.

```text
SerenDetect-2/
├── data/
│   ├── README.md
│   ├── raw/
│   │   └── dryad_ipac/
│   │       └── ipacdata_revised/
│   │           ├── classification/
│   │           │   ├── ADP/
│   │           │   ├── Collagen/
│   │           │   ├── control/
│   │           │   ├── TRAP6/
│   │           │   └── U46619/
│   │           ├── mixedconc/
│   │           └── subject1/ ... subject4/
│   └── processed/
├── notebooks/
├── src/
├── graphs/
├── metrics/
├── README.md
├── LICENSE
└── .gitignore
```

## 5. Data Management

- Original dataset files are excluded from Git using `.gitignore`.
- Keep the original dataset unchanged.
- Store processed data separately under `data/processed/`.
- Maintain identical preprocessing procedures and data splits across team members.
- Use fixed random seeds and shared split files for reproducibility.

## 6. Licensing and References

**Dataset License:** CC0 1.0 Universal
[https://creativecommons.org/publicdomain/zero/1.0/](https://creativecommons.org/publicdomain/zero/1.0/)

**Project Code License:** MIT License (see root `LICENSE` file).

The project code license does not replace the original dataset license.

**Dataset Citation:**

Zhou, Yuqi; Yasumoto, Atsushi; Lei, Cheng; Huang, Chun-Jung; Kobayashi, Hirofumi; Wu, Yunzhao; Yan, Sheng; Sun, Chia-Wei; Yatomi, Yutaka; Goda, Keisuke (2020). _Intelligent classification of platelet aggregates by agonist type_ [Dataset]. Dryad. [https://doi.org/10.5061/dryad.fn2z34tpz](https://doi.org/10.5061/dryad.fn2z34tpz)

### Related Research Paper

Zhou, Y., Yasumoto, A., Lei, C., Huang, C.-J., Kobayashi, H., Wu, Y., Yan, S., Sun, C.-W., Yatomi, Y., & Goda, K. (2020). Intelligent classification of platelet aggregates by agonist type. _eLife, 9_, e52938. [https://doi.org/10.7554/eLife.52938](https://doi.org/10.7554/eLife.52938)

# Data

The dataset is NOT stored in this repository (about 2.7 GB).

## Dataset

- Name: Intelligent classification of platelet aggregates by agonist type (iPAC)
- Source: Dryad
- DOI: https://doi.org/10.5061/dryad.fn2z34tpz
- File: ipacdata_revised.zip
- Page: https://datadryad.org/dataset/doi:10.5061/dryad.fn2z34tpz
  (a free Dryad login is needed to download)
- License: [## Dataset License
  CC0 1.0 Universal (Public Domain Dedication)
  https://creativecommons.org/publicdomain/zero/1.0/]

## Related paper

Y. Zhou, A. Yasumoto, C. Lei, C.-J. Huang, H. Kobayashi, Y. Wu, S. Yan,
C.-W. Sun, Y. Yatomi, and K. Goda, "Intelligent classification of platelet
aggregates by agonist type", eLife 9, e52938 (2020).

## Folders we use

- classification/: 5 classes (ADP, Collagen, control, TRAP6, U46619),
  about 12,000 grayscale .tif images per class (counts from our download)
- Also present, not used yet: mixedconc/, subject1/ to subject4/

## Where to put it

Unzip so the path is:
data/raw/dryad_ipac/ipacdata_revised/classification/<class folders>

Anything under data/ is ignored by Git, so these files are never committed.

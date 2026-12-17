# speaker-similarity-decisions

Replication package for "Pairwise system choices based on speaker-embedding similarity and listener judgments in two Voice Conversion Challenges" (Jinkyu Lee, submitted to The Journal of the Acoustical Society of America).

## Timeline
- `c45635c` (15 Dec 2026): analysis plan (`analysis_plan/analysis_plan_v1.md`), committed before any agreement statistic between embeddings and listeners was computed. This is not an external preregistration.
- `ac13310`: prespecified analyses (v1).
- `6e86b61` and later: post hoc analyses added during revision (held-out listener panels, selection contrast, crossed bootstrap, stimulus-matched scores, RQ3 robustness, threshold validation). Deviations from the plan are listed in Supplementary Section S7 of the article.

## Data (not redistributed here)
- VCC 2018 database and listening-test results: University of Edinburgh DataShare, https://doi.org/10.7488/ds/2337 (CC BY 4.0). `code/download_vcc2018.py` fetches the files.
- VCC 2020 listening-test release: https://github.com/nii-yamagishilab/VCC2020-listeningtest (v1.0.1, commit 31f913c), https://doi.org/10.5281/zenodo.4345997.

## Contents
- `code/`: trial and cell table builders (`build_*`), speaker-embedding scoring (`embed.py`; GE2E, ECAPA, ResNet34, x-vector), prosodic descriptors (`prosody.py`), prespecified analyses (`analysis.py`, `rq3.py`, `ci_cluster.py`), post hoc analyses (`analysis_r1*.py`, `analysis_r2*.py`), tables and figures (`make_tables*.py`, `figures.py`, `make_fig1.py`, `make_fig2.py`).
- `derived/`: cell-level tables (listener "same" shares, embedding scores, descriptors) and VCC 2018 trial table without listener-identifying information beyond the anonymous codes in the public release.
- `results/`: JSON outputs behind every table and figure; `R1_additional_analyses.md`, `R2_additional_analyses.md`.
- `figures/`: `Figure1.pdf` and `Figure2.pdf` are the article figures (`python code/make_fig1.py .`, `python code/make_fig2.py .`). The `fig*_*.pdf` files are figures of the v1 analysis.

## Environment
Python 3.11; numpy, scipy, pandas, statsmodels, matplotlib; speechbrain and resemblyzer/wespeaker for the encoders (see headers of `embed.py`). Random seeds are set in each script.

## License
Code: MIT. Derived tables follow the licenses of the source data (CC BY 4.0).
# R1 additional analyses (run 2026-12-16 after review R1; code: EXP_실험/code/analysis_r1.py, analysis_r1b.py, make_tables_v2.py)

All numbers below are copied from results/r1_vcc2020.json, r1_vcc2018.json, r1b.json and tables_v2.md. These analyses were added after the pre-specified analysis plan (commit c45635c) and must be reported as post-hoc revisions (Appendix A / Supplementary).

## R1-1 Independent three-panel decision test (replaces the v1 half-panel baseline; review items 1, 5)
Problem in v1: resolved pairs were selected with the full panel and the same listeners were then split into halves to give the listener reference (96-99%), so the listener reference was selection-biased.
New design: listeners split at random into thirds (100 splits x 3 role rotations = 300 evaluations). Panel A selects pairs whose 'same' shares differ (|dA| > 1.96 x binomial SE, smoothing (s+0.5)/(n+1)). Panel B gives the listener decision. Panel C is the reference for both panel B and the encoders, on the same selected pairs. Ties in panel B count as 0.5. Delta = A(panel B) - A(encoder), 95% interval from 2,000 condition-cluster bootstrap resamples (paired), two-sided bootstrap p, Holm over 4 encoders.

| Data | pairs selected (mean of 300) | ratings/cell in panel B | panel B | GE2E | ECAPA | ResNet34 | x-vector |
|-|-|-|-|-|-|-|-|
| 2020 EN intra | 1857 of 7440 | 9.0 | 0.935 | 0.945 (D -0.010 [-0.020, -0.000], Holm p 0.18) | 0.937 (-0.002 [-0.012, +0.009], 1.00) | 0.936 (-0.001 [-0.011, +0.011], 1.00) | 0.926 (+0.010 [-0.003, +0.021], 0.35) |
| 2020 EN cross | 1114 of 9072 | 6.0 | 0.799 | 0.815 (-0.016 [-0.037, +0.007], 0.26) | 0.847 (-0.048 [-0.060, -0.036], 0.002) | 0.838 (-0.039 [-0.053, -0.026], 0.002) | 0.784 (+0.015 [-0.011, +0.044], 0.28) |
| 2020 JA intra | 2108 of 7440 | 9.9 | 0.946 | 0.950 (-0.005, 0.36) | 0.936 (+0.010 [-0.002, +0.025], 0.36) | 0.937 (+0.009, 0.36) | 0.936 (+0.010 [+0.002, +0.017], 0.056) |
| 2020 JA cross | 1430 of 9072 | 6.6 | 0.836 | 0.824 (+0.012, 0.45) | 0.853 (-0.017, 0.12) | 0.857 (-0.020 [-0.032, -0.007], 0.012) | 0.806 (+0.030 [+0.007, +0.058], 0.018) |
| 2018 HUB | 373 of 4416 | 4.4 | 0.785 | 0.811 (-0.026, 0.054) | 0.823 (-0.038, 0.002) | 0.821 (-0.036, 0.002) | 0.841 (-0.056 [-0.077, -0.034], 0.002) |
| 2018 SPOKE | 83 of 1056 | 4.5 | 0.751 | 0.819 (-0.068, 0.002) | 0.811 (-0.060, 0.002) | 0.819 (-0.068, 0.002) | 0.818 (-0.067, 0.002) |
Panel-B 95% intervals: EN intra [0.921, 0.945]; EN cross [0.771, 0.823]; JA intra [0.937, 0.952]; JA cross [0.816, 0.855]; HUB [0.743, 0.816]; SPOKE [0.677, 0.811].
Interpretation: with an independent reference, no encoder was less consistent than one third of the listener panel (about 9-10 ratings per cell) in intra-lingual conversion (all Holm-adjusted p >= 0.05; smallest: x-vector JA intra, +0.010, Holm p 0.056). In cross-lingual conversion ECAPA and ResNet34 agreed MORE often with the reference panel than a 6-rating panel B did (EN), and x-vector less often (JA cross +0.030, Holm p 0.018). In VCC 2018 (about 4.4 ratings per cell in panel B) all encoders were more consistent than panel B. The v1 statement "listener half-panels 96-99% > embeddings 83-95%, H2 supported" does NOT hold once the reference is independent: H2 (encoder agreement below listener agreement for every encoder) is not supported by the corrected test.

## R1-2 Listener-equivalent panel size (new, exploratory)
Panel B was subsampled (12.5, 25, 50, 75, 100% of its listeners); agreement with panel C as a function of mean ratings per cell:
- 2020 EN intra: 1.1 -> 0.635; 2.2 -> 0.757; 4.55 -> 0.881; 6.67 -> 0.919; 8.96 -> 0.935. Encoders: GE2E, ECAPA, ResNet34 >= 8.96 ratings per cell (exceed the largest panel B); x-vector equivalent to about 7.5 ratings per cell.
- 2020 EN cross: 0.77 -> 0.555; 1.51 -> 0.624; 2.99 -> 0.721; 4.48 -> 0.770; 5.97 -> 0.799. GE2E/ECAPA/ResNet34 >= 5.97; x-vector about 5.1.
- 2020 JA intra: 1.25 -> 0.662; 2.5 -> 0.803; 4.96 -> 0.903; 7.4 -> 0.933; 9.9 -> 0.946. GE2E >= 9.9; ECAPA about 7.9; ResNet34 about 8.1; x-vector about 7.9.
- 2020 JA cross: 0.83 -> 0.566; 1.67 -> 0.656; 3.31 -> 0.763; 4.93 -> 0.811; 6.6 -> 0.836. ECAPA, ResNet34 >= 6.6; GE2E about 5.7; x-vector about 4.7.
- 2018 HUB: 0.56 -> 0.537; 1.11 -> 0.595; 2.18 -> 0.690; 3.25 -> 0.749; 4.36 -> 0.785; all encoders >= 4.36.
- 2018 SPOKE: 0.57 -> 0.527; 1.14 -> 0.575; 2.22 -> 0.655; 3.32 -> 0.716; 4.45 -> 0.751; all encoders >= 4.45.
Total ratings per cell (full panel): EN intra 26.9, EN cross 17.9, JA intra 29.7, JA cross 19.8, HUB 13.1, SPOKE 13.4.
Agreement by panel-A gap (encoders, agreement with panel C) is in r1_*.json 'by_panelA_gap'. The v1 listener-gap result (72-90% when the full-panel difference is 0.1-0.3) used full-panel selection and is retained only descriptively.

## R1-3 Fair top-1 / top-3 / regret (review item 6)
Half panel A picks (random tie-break) and the encoder picks; both judged by the held-out half B (100 splits x 2 rotations). top-3 = pick within the three highest panel-B shares (tie inclusive). Regret = max share in B - share of the pick in B.
- 2020 EN intra: panel 0.57/0.58, regret 0.059; GE2E 0.62/0.64, 0.047; ECAPA 0.67/0.69, 0.041; ResNet34 0.71/0.73, 0.049; x-vector 0.64/0.65, 0.062. Note: on average 6.55 of 31 systems tied at the best panel-B share (many at 100% 'same'), so top-1 is inflated in this dataset.
- 2020 EN cross: panel 0.15/0.29, 0.228; GE2E 0.20/0.36, 0.195; ECAPA 0.22/0.37, 0.183; ResNet34 0.17/0.32, 0.203; x-vector 0.19/0.34, 0.200.
- 2020 JA intra: panel 0.29/0.34, 0.089; GE2E 0.45/0.49, 0.061; ECAPA 0.30/0.35, 0.068; ResNet34 0.54/0.59, 0.053; x-vector 0.37/0.40, 0.076.
- 2020 JA cross: panel 0.18/0.30, 0.205; GE2E 0.16/0.33, 0.208; ECAPA 0.11/0.27, 0.232; ResNet34 0.11/0.25, 0.251; x-vector 0.17/0.32, 0.223.
- 2018 HUB: panel 0.25/0.28, 0.263; GE2E/ECAPA/ResNet34 0.38/0.45, 0.153-0.154; x-vector 0.40/0.46, 0.160. (GE2E, ECAPA, ResNet34 chose the same system in every condition.)
- 2018 SPOKE: panel 0.26/0.50, 0.236; GE2E/ECAPA/ResNet34 0.57/0.84, 0.079-0.080; x-vector 0.51/0.82, 0.088.
Regret difference (half panel - encoder), condition bootstrap: positive (encoder better) in EN intra (0.012 to 0.018 except x-vector -0.004), EN cross (0.025-0.045), JA intra (0.013-0.036), HUB (0.103-0.109), SPOKE (0.147-0.156); negative in JA cross (-0.003 to -0.046). Intervals in r1_*.json.

## R1-4 Dependence (review item 3)
Crossed bootstrap (500 resamples of systems and conditions jointly) for L2, L3 and L3-L2 (Table 1 v2). L3-L2 intervals included zero for every encoder and dataset except ECAPA in EN cross (+0.096 [+0.03, +0.18]) and JA cross (+0.091 [+0.02, +0.18]). Intervals are wider than the v1 condition bootstrap (e.g. EN intra GE2E L3 0.82 [0.70, 0.89]).
Leave-one-target-speaker-out and leave-one-source-speaker-out L3 ranges (ECAPA): EN intra 0.80-0.82 (target), 0.79-0.82 (source); EN cross 0.68-0.72; JA intra 0.77-0.83; HUB 0.63-0.65; SPOKE 0.69-0.73. Full ranges for all encoders in r1_*.json.

## R1-5 VCC 2018 'VCC2SFX' exclusion (review item 4)
14,811 to-target trials; 7,221 excluded (HUB 4,842 of 9,867; SPOKE 2,379 of 4,944). All excluded trials carry the source label VCC2SFX. 'Same' rate: included 0.569, excluded 0.556. Excluded share by system 43.3-54.0%; by target speaker 47.9-49.8%. System-level listener means with and without the excluded trials: Spearman 0.98 (HUB), 0.94 (SPOKE). Top system: HUB N10 with all trials, N17 with included trials only; SPOKE N10 in both. System-level agreement (L1) with listener means from all trials vs included trials: HUB GE2E 0.73 vs 0.71, ECAPA 0.75 vs 0.72, ResNet34 0.83 vs 0.81, x-vector 0.93 vs 0.94; SPOKE GE2E 0.76 vs 0.74, ECAPA 0.85 vs 0.80, ResNet34 0.80 vs 0.80, x-vector 0.91 vs 0.82.

## R1-6 RQ3 robustness (review item 7)
Binomial GLM on cell counts with system and target fixed effects, system-clustered SE (576 cells), standardised coefficients (SE, p):
- GE2E: target +0.546 (0.117), source +0.031 (0.063, p 0.62), |dF0 median| -0.382 (0.087, p<0.001), duration +0.036 (0.031, p 0.24), F0 range -0.104 (0.126, p 0.41), MOS +0.307 (0.088, p<0.001)
- ECAPA: target +0.660 (0.093), source +0.027 (0.069, p 0.70), dF0 -0.416 (0.085), duration -0.032 (0.045, p 0.48), range -0.044 (0.125), MOS +0.300 (0.064)
- ResNet34: target +0.850 (0.158), source +0.039 (0.067, p 0.56), dF0 -0.427 (0.083), duration -0.014 (0.039), range -0.082 (0.113), MOS +0.253 (0.073, p 0.001)
- x-vector: target +0.493 (0.066), source -0.058 (0.084, p 0.49), dF0 -0.429 (0.076), duration +0.016 (0.045), range -0.065 (0.130), MOS +0.318 (0.080)
Trial-level Bayesian binomial mixed model (variational Bayes; random intercepts for listener, system, target; 7,590 trials), posterior mean (SD): dF0 -0.453 (0.037) GE2E, -0.497 (0.036) ECAPA, -0.512 (0.037) ResNet34, -0.490 (0.037) x-vector; MOS +0.346 (0.030), +0.326 (0.030), +0.265 (0.030), +0.340 (0.030); source score +0.03 (0.029), +0.071 (0.030), +0.091 (0.030), -0.059 (0.028); duration +0.054 (0.028), -0.030, -0.014, +0.045.
By gender (GLM): dF0 same-gender -0.33 to -0.41 (all p<0.001), cross-gender -0.29 to -0.33 (p 0.004-0.022); MOS same-gender +0.23 to +0.33 (p 0.009-0.058), cross-gender +0.18 to +0.30 (p 0.001-0.041).
VIF of the six standardised predictors 1.05-1.76. Correlation MOS-|dF0| across cells: Pearson -0.09, Spearman -0.01.
Exact p of the LMM GE2E duration coefficient: beta 0.080, SE 0.043, p 0.065.

## R1-7 Abstention threshold transfer (review item 10)
Threshold on |encoder difference| chosen as the smallest value giving >= 97% agreement on full-panel resolved pairs (binomial z test) in 2020 EN intra, then applied unchanged elsewhere (coverage, accuracy on kept pairs):
- GE2E delta 0.0175: EN intra 0.926/0.972; EN cross 0.926/0.902; JA intra 0.934/0.970; JA cross 0.913/0.881; HUB 0.894/0.895; SPOKE 0.956/0.951
- ECAPA 0.065: 0.892/0.970; 0.869/0.960; 0.904/0.967; 0.843/0.943; 0.825/0.941; 0.887/0.951
- ResNet34 0.0925: 0.852/0.970; 0.824/0.959; 0.875/0.972; 0.809/0.953; 0.779/0.947; 0.884/0.979
- x-vector 0.010: 0.714/0.973; 0.621/0.906; 0.760/0.978; 0.603/0.920; 0.817/0.982; 0.846/0.963
A threshold fixed on one dataset did not keep the 97% target on cross-lingual data or VCC 2018 for GE2E and x-vector.

## R1-8 Cross-lingual confound (review item 9)
VCC 2020: 31 teams in task 1, 28 in task 2, 26 in both. Restricted to the 26 common teams (full-panel resolved pairs, binomial z test), decision agreement intra vs cross:
- EN listeners: GE2E 0.941 vs 0.888; ECAPA 0.939 vs 0.926; ResNet34 0.938 vs 0.913; x-vector 0.896 vs 0.833 (resolved pairs 2,551 vs 2,639; mean 'same' share 0.74 vs 0.54).
- JA listeners: GE2E 0.943 vs 0.858; ECAPA 0.933 vs 0.899; ResNet34 0.934 vs 0.902; x-vector 0.928 vs 0.843 (2,496 vs 3,191 pairs; 0.73 vs 0.51).
The intra/cross difference persists with the same teams, but task 2 also differs in source speakers (other languages), target speakers and overall 'same' rate, so it cannot be attributed to language alone.

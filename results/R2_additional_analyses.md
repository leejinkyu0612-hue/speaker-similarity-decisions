# R2 additional analyses (post hoc; not in the analysis plan c45635c)

All analyses below respond to review R2. They were run with analysis_r2.py (100 random three-way listener splits x 3 rotations = 300 panel assignments per data set) and analysis_r2b.py. Panel A selects pairs (z-test on smoothed shares, |z|>1.96), panel B is the listener decision, panel C is the reference. Agreement is pooled over all evaluated pairs in all splits (weighted by pair evaluations, not averaged per split). Ties in panel B count 0.5; ties in panel C are excluded (main) or counted 0.5 for every judge (sensitivity); missing encoder scores count 0.5. The 300 splits are not treated as independent samples; uncertainty comes from resampling conditions (and systems).

## R2-1. Held-out comparison: VCC 2020, listener IDs as released

Delta = A(panel B) - A(encoder); negative = encoder more consistent with panel C. p = two-sided condition-bootstrap p, 2*min(P(d<=0),P(d>=0)), 10,000 resamples, floor 1e-4; Holm over the four centroid encoders within data set. CIs are unadjusted percentile intervals. Crossed CI = 2,000 joint resamples of conditions and systems (pair weight = w_cond x w_sys_i x w_sys_j). LOO = range of Delta when one system / source / target speaker is left out.

| Data set | A(panel B) | Encoder | A(enc) | Delta | 95% CI (conditions) | p (Holm) | 95% CI (crossed) | LOO system | LOO source | LOO target |
|-|-|-|-|-|-|-|-|-|-|-|
| VCC2020-en-cross | 0.796 | GE2E | 0.813 | -0.018 | [-0.038, +0.004] | 0.1078 (0.2156) | [-0.054, +0.036] | -0.027..-0.012 | -0.023..-0.010 | -0.034..-0.010 |
| VCC2020-en-cross | 0.796 | ECAPA | 0.845 | -0.049 | [-0.061, -0.037] | 0.0001 (0.0004) | [-0.075, -0.019] | -0.054..-0.047 | -0.052..-0.043 | -0.051..-0.047 |
| VCC2020-en-cross | 0.796 | ResNet34 | 0.837 | -0.041 | [-0.055, -0.029] | 0.0001 (0.0004) | [-0.068, -0.010] | -0.045..-0.039 | -0.045..-0.036 | -0.046..-0.038 |
| VCC2020-en-cross | 0.796 | x-vector | 0.783 | +0.013 | [-0.011, +0.040] | 0.3242 (0.3242) | [-0.031, +0.083] | +0.002..+0.020 | +0.003..+0.022 | -0.005..+0.022 |
| VCC2020-en-intra | 0.935 | GE2E | 0.945 | -0.010 | [-0.020, -0.000] | 0.0410 (0.1640) | [-0.029, +0.009] | -0.013..-0.009 | -0.015..-0.005 | -0.017..-0.006 |
| VCC2020-en-intra | 0.935 | ECAPA | 0.937 | -0.003 | [-0.013, +0.009] | 0.5852 (1.0000) | [-0.027, +0.031] | -0.012..-0.001 | -0.009..-0.000 | -0.008..+0.001 |
| VCC2020-en-intra | 0.935 | ResNet34 | 0.936 | -0.001 | [-0.012, +0.011] | 0.8170 (1.0000) | [-0.028, +0.032] | -0.010..+0.001 | -0.006..+0.002 | -0.009..+0.003 |
| VCC2020-en-intra | 0.935 | x-vector | 0.925 | +0.010 | [-0.002, +0.022] | 0.1210 (0.3630) | [-0.017, +0.050] | +0.001..+0.013 | +0.002..+0.015 | +0.004..+0.014 |
| VCC2020-ja-cross | 0.836 | GE2E | 0.824 | +0.012 | [-0.015, +0.044] | 0.4394 (0.4394) | [-0.032, +0.085] | -0.002..+0.018 | +0.006..+0.022 | -0.011..+0.025 |
| VCC2020-ja-cross | 0.836 | ECAPA | 0.853 | -0.017 | [-0.031, -0.000] | 0.0464 (0.0928) | [-0.050, +0.028] | -0.023..-0.012 | -0.025..-0.008 | -0.024..-0.012 |
| VCC2020-ja-cross | 0.836 | ResNet34 | 0.857 | -0.020 | [-0.032, -0.008] | 0.0012 (0.0036) | [-0.050, +0.016] | -0.028..-0.017 | -0.027..-0.012 | -0.025..-0.018 |
| VCC2020-ja-cross | 0.836 | x-vector | 0.804 | +0.032 | [+0.010, +0.059] | 0.0008 (0.0032) | [-0.020, +0.109] | +0.015..+0.039 | +0.010..+0.044 | +0.017..+0.037 |
| VCC2020-ja-intra | 0.945 | GE2E | 0.950 | -0.005 | [-0.012, +0.003] | 0.1986 (0.4086) | [-0.020, +0.015] | -0.007..-0.003 | -0.008..-0.002 | -0.009..-0.002 |
| VCC2020-ja-intra | 0.945 | ECAPA | 0.935 | +0.009 | [-0.003, +0.025] | 0.1516 (0.4086) | [-0.023, +0.054] | -0.001..+0.011 | +0.005..+0.012 | -0.001..+0.018 |
| VCC2020-ja-intra | 0.945 | ResNet34 | 0.937 | +0.008 | [-0.002, +0.021] | 0.1362 (0.4086) | [-0.020, +0.046] | -0.001..+0.010 | +0.007..+0.010 | -0.002..+0.013 |
| VCC2020-ja-intra | 0.945 | x-vector | 0.935 | +0.010 | [+0.002, +0.017] | 0.0196 (0.0784) | [-0.014, +0.042] | -0.000..+0.012 | +0.004..+0.013 | +0.005..+0.013 |

Panel C tie rate and missing rate (share of within-condition pairs where panel B or C had no rating of one system).

| Data set | pairs | panel-C tie rate | missing rate |
|-|-|-|-|
| VCC2020-en-cross | 9072 | 0.067 | 0.005 |
| VCC2020-en-intra | 7440 | 0.106 | 0.000 |
| VCC2020-ja-cross | 9072 | 0.055 | 0.001 |
| VCC2020-ja-intra | 7440 | 0.069 | 0.000 |

### Circular vs independent selection with the same panels B and C
Pairs selected by the pooled panel (A+B+C, circular) vs by panel A only (independent); panel B decision and panel C reference unchanged. Ties 0.5 = panel C ties kept and scored 0.5 for every judge (independent selection).

| Data set | pairs selected per split (circular) | A(B) circular / independent | GE2E circular / independent | ECAPA circular / independent | ResNet34 circular / independent | x-vector circular / independent | A(B) ties 0.5 | GE2E ties 0.5 | ECAPA ties 0.5 | ResNet34 ties 0.5 | x-vector ties 0.5 |
|-|-|-|-|-|-|-|-|-|-|-|-|
| VCC2020-en-cross | 2726 | 0.929 / 0.796 | 0.861 / 0.813 | 0.908 / 0.845 | 0.897 / 0.837 | 0.817 / 0.783 | 0.782 | 0.799 | 0.829 | 0.822 | 0.770 |
| VCC2020-en-intra | 3490 | 0.962 / 0.935 | 0.942 / 0.945 | 0.932 / 0.937 | 0.928 / 0.936 | 0.905 / 0.925 | 0.926 | 0.936 | 0.929 | 0.927 | 0.917 |
| VCC2020-ja-cross | 3256 | 0.942 / 0.836 | 0.850 / 0.824 | 0.887 / 0.853 | 0.888 / 0.857 | 0.827 / 0.804 | 0.826 | 0.814 | 0.843 | 0.846 | 0.795 |
| VCC2020-ja-intra | 3606 | 0.968 / 0.945 | 0.945 / 0.950 | 0.933 / 0.935 | 0.929 / 0.937 | 0.927 / 0.935 | 0.941 | 0.945 | 0.931 | 0.932 | 0.931 |

### All within-condition pairs binned by the panel-A gap |dA| (bins from panel A only; panel C judges)

| Data set | bin | pairs per split | share selected by A | A(B) | GE2E | ECAPA | ResNet34 | x-vector |
|-|-|-|-|-|-|-|-|-|
| VCC2020-en-cross | [0,0.1) | 2001.5 | 0.0 | 0.604 | 0.626 | 0.644 | 0.636 | 0.599 |
| VCC2020-en-cross | [0.1,0.2) | 1810.5 | 0.0 | 0.618 | 0.639 | 0.662 | 0.655 | 0.612 |
| VCC2020-en-cross | [0.2,0.3) | 1513.7 | 0.0 | 0.644 | 0.663 | 0.69 | 0.682 | 0.633 |
| VCC2020-en-cross | >=0.3 | 3071.5 | 0.362 | 0.732 | 0.749 | 0.781 | 0.772 | 0.717 |
| VCC2020-en-intra | [0,0.1) | 1738.1 | 0.0 | 0.653 | 0.683 | 0.686 | 0.667 | 0.63 |
| VCC2020-en-intra | [0.1,0.2) | 1321.8 | 0.0 | 0.697 | 0.727 | 0.72 | 0.707 | 0.674 |
| VCC2020-en-intra | [0.2,0.3) | 991.4 | 0.007 | 0.759 | 0.784 | 0.774 | 0.769 | 0.743 |
| VCC2020-en-intra | >=0.3 | 2593.8 | 0.713 | 0.905 | 0.916 | 0.908 | 0.906 | 0.893 |
| VCC2020-ja-cross | [0,0.1) | 1974.6 | 0.0 | 0.618 | 0.615 | 0.635 | 0.632 | 0.605 |
| VCC2020-ja-cross | [0.1,0.2) | 1794.6 | 0.0 | 0.637 | 0.631 | 0.654 | 0.651 | 0.619 |
| VCC2020-ja-cross | [0.2,0.3) | 1497.8 | 0.0 | 0.669 | 0.662 | 0.688 | 0.687 | 0.65 |
| VCC2020-ja-cross | >=0.3 | 3296.1 | 0.436 | 0.776 | 0.765 | 0.794 | 0.795 | 0.747 |
| VCC2020-ja-intra | [0,0.1) | 1892.6 | 0.0 | 0.62 | 0.655 | 0.657 | 0.656 | 0.625 |
| VCC2020-ja-intra | [0.1,0.2) | 1365.0 | 0.0 | 0.673 | 0.701 | 0.701 | 0.694 | 0.675 |
| VCC2020-ja-intra | [0.2,0.3) | 966.6 | 0.008 | 0.755 | 0.772 | 0.768 | 0.759 | 0.754 |
| VCC2020-ja-intra | >=0.3 | 2701.6 | 0.777 | 0.924 | 0.929 | 0.914 | 0.914 | 0.913 |

### Embedding computed on the presented stimuli (VCC 2020)
exact = mean trial-level cosine between the presented converted file and the presented reference file, aggregated per cell over the fixed stimulus list (responses not used). Cross-lingual: exactEN = English references only, exactL2 = other-language references only. Cells show A / Delta (condition-bootstrap p).

| Data set | Encoder | centroid | exact | exactEN | exactL2 |
|-|-|-|-|-|-|
| VCC2020-en-cross | GE2E | 0.813 / -0.018 (0.1078) | 0.827 / -0.032 (0.0002) | 0.786 / +0.009 (0.5356) | 0.831 / -0.035 (0.0001) |
| VCC2020-en-cross | ECAPA | 0.845 / -0.049 (0.0001) | 0.845 / -0.050 (0.0001) | 0.819 / -0.023 (0.0068) | 0.845 / -0.049 (0.0001) |
| VCC2020-en-cross | ResNet34 | 0.837 / -0.041 (0.0001) | 0.839 / -0.043 (0.0001) | 0.817 / -0.021 (0.0126) | 0.841 / -0.045 (0.0001) |
| VCC2020-en-cross | x-vector | 0.783 / +0.013 (0.3242) | 0.785 / +0.011 (0.4200) | 0.734 / +0.062 (0.0001) | 0.788 / +0.008 (0.4948) |
| VCC2020-en-intra | GE2E | 0.945 / -0.010 (0.0410) | 0.944 / -0.009 (0.0860) | - | - |
| VCC2020-en-intra | ECAPA | 0.937 / -0.003 (0.5852) | 0.936 / -0.001 (0.7722) | - | - |
| VCC2020-en-intra | ResNet34 | 0.936 / -0.001 (0.8170) | 0.935 / -0.001 (0.8726) | - | - |
| VCC2020-en-intra | x-vector | 0.925 / +0.010 (0.1210) | 0.920 / +0.015 (0.0336) | - | - |
| VCC2020-ja-cross | GE2E | 0.824 / +0.012 (0.4394) | 0.832 / +0.004 (0.8372) | 0.805 / +0.032 (0.0508) | 0.831 / +0.005 (0.7636) |
| VCC2020-ja-cross | ECAPA | 0.853 / -0.017 (0.0464) | 0.849 / -0.012 (0.1100) | 0.830 / +0.006 (0.4958) | 0.840 / -0.004 (0.6152) |
| VCC2020-ja-cross | ResNet34 | 0.857 / -0.020 (0.0012) | 0.853 / -0.016 (0.0312) | 0.831 / +0.005 (0.5564) | 0.854 / -0.018 (0.0272) |
| VCC2020-ja-cross | x-vector | 0.804 / +0.032 (0.0008) | 0.802 / +0.034 (0.0022) | 0.754 / +0.082 (0.0001) | 0.801 / +0.036 (0.0036) |
| VCC2020-ja-intra | GE2E | 0.950 / -0.005 (0.1986) | 0.949 / -0.004 (0.3722) | - | - |
| VCC2020-ja-intra | ECAPA | 0.935 / +0.009 (0.1516) | 0.933 / +0.012 (0.1288) | - | - |
| VCC2020-ja-intra | ResNet34 | 0.937 / +0.008 (0.1362) | 0.936 / +0.009 (0.1116) | - | - |
| VCC2020-ja-intra | x-vector | 0.935 / +0.010 (0.0196) | 0.930 / +0.015 (0.0004) | - | - |

## R2-1. Held-out comparison: VCC 2018 (SFX trials excluded)

Delta = A(panel B) - A(encoder); negative = encoder more consistent with panel C. p = two-sided condition-bootstrap p, 2*min(P(d<=0),P(d>=0)), 10,000 resamples, floor 1e-4; Holm over the four centroid encoders within data set. CIs are unadjusted percentile intervals. Crossed CI = 2,000 joint resamples of conditions and systems (pair weight = w_cond x w_sys_i x w_sys_j). LOO = range of Delta when one system / source / target speaker is left out.

| Data set | A(panel B) | Encoder | A(enc) | Delta | 95% CI (conditions) | p (Holm) | 95% CI (crossed) | LOO system | LOO source | LOO target |
|-|-|-|-|-|-|-|-|-|-|-|
| VCC2018-HUB | 0.785 | GE2E | 0.812 | -0.027 | [-0.056, +0.001] | 0.0588 (0.0588) | [-0.073, +0.037] | -0.034..-0.018 | -0.038..-0.021 | -0.041..-0.015 |
| VCC2018-HUB | 0.785 | ECAPA | 0.823 | -0.038 | [-0.060, -0.018] | 0.0002 (0.0006) | [-0.077, +0.013] | -0.047..-0.033 | -0.040..-0.034 | -0.047..-0.025 |
| VCC2018-HUB | 0.785 | ResNet34 | 0.819 | -0.034 | [-0.059, -0.012] | 0.0016 (0.0032) | [-0.079, +0.025] | -0.042..-0.028 | -0.037..-0.031 | -0.042..-0.025 |
| VCC2018-HUB | 0.785 | x-vector | 0.841 | -0.056 | [-0.076, -0.034] | 0.0001 (0.0004) | [-0.092, -0.011] | -0.063..-0.051 | -0.064..-0.052 | -0.064..-0.046 |
| VCC2018-SPO | 0.751 | GE2E | 0.818 | -0.066 | [-0.100, -0.039] | 0.0001 (0.0004) | [-0.126, +0.017] | -0.087..-0.059 | -0.072..-0.061 | -0.077..-0.050 |
| VCC2018-SPO | 0.751 | ECAPA | 0.809 | -0.057 | [-0.098, -0.018] | 0.0036 (0.0036) | [-0.115, +0.041] | -0.084..-0.050 | -0.073..-0.047 | -0.088..-0.040 |
| VCC2018-SPO | 0.751 | ResNet34 | 0.820 | -0.069 | [-0.104, -0.037] | 0.0001 (0.0004) | [-0.122, +0.001] | -0.081..-0.063 | -0.079..-0.060 | -0.088..-0.053 |
| VCC2018-SPO | 0.751 | x-vector | 0.820 | -0.068 | [-0.104, -0.036] | 0.0001 (0.0004) | [-0.124, +0.010] | -0.081..-0.062 | -0.079..-0.059 | -0.093..-0.050 |

Panel C tie rate and missing rate (share of within-condition pairs where panel B or C had no rating of one system).

| Data set | pairs | panel-C tie rate | missing rate |
|-|-|-|-|
| VCC2018-HUB | 4416 | 0.112 | 0.054 |
| VCC2018-SPO | 1056 | 0.112 | 0.048 |

### Circular vs independent selection with the same panels B and C
Pairs selected by the pooled panel (A+B+C, circular) vs by panel A only (independent); panel B decision and panel C reference unchanged. Ties 0.5 = panel C ties kept and scored 0.5 for every judge (independent selection).

| Data set | pairs selected per split (circular) | A(B) circular / independent | GE2E circular / independent | ECAPA circular / independent | ResNet34 circular / independent | x-vector circular / independent | A(B) ties 0.5 | GE2E ties 0.5 | ECAPA ties 0.5 | ResNet34 ties 0.5 | x-vector ties 0.5 |
|-|-|-|-|-|-|-|-|-|-|-|-|
| VCC2018-HUB | 1121 | 0.922 / 0.785 | 0.854 / 0.812 | 0.878 / 0.823 | 0.882 / 0.819 | 0.919 / 0.841 | 0.764 | 0.789 | 0.799 | 0.796 | 0.816 |
| VCC2018-SPO | 266 | 0.918 / 0.751 | 0.910 / 0.818 | 0.908 / 0.809 | 0.907 / 0.820 | 0.912 / 0.820 | 0.733 | 0.795 | 0.787 | 0.797 | 0.797 |

### All within-condition pairs binned by the panel-A gap |dA| (bins from panel A only; panel C judges)

| Data set | bin | pairs per split | share selected by A | A(B) | GE2E | ECAPA | ResNet34 | x-vector |
|-|-|-|-|-|-|-|-|-|
| VCC2018-HUB | [0,0.1) | 814.6 | 0.0 | 0.584 | 0.613 | 0.64 | 0.638 | 0.664 |
| VCC2018-HUB | [0.1,0.2) | 727.9 | 0.0 | 0.591 | 0.622 | 0.648 | 0.646 | 0.673 |
| VCC2018-HUB | [0.2,0.3) | 617.4 | 0.0 | 0.614 | 0.644 | 0.664 | 0.663 | 0.691 |
| VCC2018-HUB | >=0.3 | 1445.6 | 0.258 | 0.699 | 0.726 | 0.742 | 0.74 | 0.765 |
| VCC2018-SPO | [0,0.1) | 200.1 | 0.0 | 0.603 | 0.667 | 0.665 | 0.672 | 0.681 |
| VCC2018-SPO | [0.1,0.2) | 177.5 | 0.0 | 0.606 | 0.677 | 0.673 | 0.677 | 0.684 |
| VCC2018-SPO | [0.2,0.3) | 149.3 | 0.0 | 0.625 | 0.689 | 0.683 | 0.686 | 0.688 |
| VCC2018-SPO | >=0.3 | 342.6 | 0.245 | 0.696 | 0.758 | 0.754 | 0.757 | 0.758 |

## R2-1. Held-out comparison: VCC 2020, one token per person (sensitivity, smaller panels)

Delta = A(panel B) - A(encoder); negative = encoder more consistent with panel C. p = two-sided condition-bootstrap p, 2*min(P(d<=0),P(d>=0)), 10,000 resamples, floor 1e-4; Holm over the four centroid encoders within data set. CIs are unadjusted percentile intervals. Crossed CI = 2,000 joint resamples of conditions and systems (pair weight = w_cond x w_sys_i x w_sys_j). LOO = range of Delta when one system / source / target speaker is left out.

| Data set | A(panel B) | Encoder | A(enc) | Delta | 95% CI (conditions) | p (Holm) | 95% CI (crossed) | LOO system | LOO source | LOO target |
|-|-|-|-|-|-|-|-|-|-|-|
| VCC2020-en-cross | 0.697 | GE2E | 0.759 | -0.062 | [-0.087, -0.033] | 0.0002 (0.0004) | [-0.101, -0.001] | -0.070..-0.057 | -0.076..-0.050 | -0.082..-0.054 |
| VCC2020-en-cross | 0.697 | ECAPA | 0.786 | -0.090 | [-0.103, -0.077] | 0.0001 (0.0004) | [-0.121, -0.051] | -0.097..-0.086 | -0.096..-0.081 | -0.093..-0.086 |
| VCC2020-en-cross | 0.697 | ResNet34 | 0.775 | -0.079 | [-0.095, -0.062] | 0.0001 (0.0004) | [-0.113, -0.030] | -0.087..-0.074 | -0.084..-0.071 | -0.083..-0.074 |
| VCC2020-en-cross | 0.697 | x-vector | 0.749 | -0.052 | [-0.070, -0.034] | 0.0001 (0.0004) | [-0.091, +0.006] | -0.058..-0.046 | -0.060..-0.042 | -0.060..-0.047 |
| VCC2020-en-intra | 0.903 | GE2E | 0.937 | -0.034 | [-0.042, -0.025] | 0.0001 (0.0004) | [-0.066, -0.014] | -0.043..-0.031 | -0.039..-0.031 | -0.038..-0.030 |
| VCC2020-en-intra | 0.903 | ECAPA | 0.932 | -0.030 | [-0.040, -0.015] | 0.0002 (0.0004) | [-0.064, -0.003] | -0.037..-0.026 | -0.034..-0.027 | -0.040..-0.025 |
| VCC2020-en-intra | 0.903 | ResNet34 | 0.929 | -0.027 | [-0.038, -0.012] | 0.0012 (0.0012) | [-0.058, +0.001] | -0.034..-0.023 | -0.030..-0.024 | -0.039..-0.021 |
| VCC2020-en-intra | 0.903 | x-vector | 0.924 | -0.021 | [-0.031, -0.011] | 0.0001 (0.0004) | [-0.053, +0.010] | -0.027..-0.017 | -0.026..-0.018 | -0.027..-0.016 |
| VCC2020-ja-cross | 0.729 | GE2E | 0.786 | -0.056 | [-0.078, -0.033] | 0.0001 (0.0004) | [-0.096, +0.003] | -0.066..-0.051 | -0.064..-0.047 | -0.072..-0.048 |
| VCC2020-ja-cross | 0.729 | ECAPA | 0.794 | -0.065 | [-0.080, -0.050] | 0.0001 (0.0004) | [-0.099, -0.018] | -0.072..-0.059 | -0.077..-0.057 | -0.069..-0.061 |
| VCC2020-ja-cross | 0.729 | ResNet34 | 0.803 | -0.074 | [-0.087, -0.061] | 0.0001 (0.0004) | [-0.105, -0.040] | -0.079..-0.069 | -0.083..-0.067 | -0.076..-0.072 |
| VCC2020-ja-cross | 0.729 | x-vector | 0.771 | -0.042 | [-0.063, -0.020] | 0.0002 (0.0004) | [-0.090, +0.029] | -0.056..-0.034 | -0.055..-0.033 | -0.046..-0.034 |
| VCC2020-ja-intra | 0.885 | GE2E | 0.929 | -0.044 | [-0.050, -0.039] | 0.0001 (0.0004) | [-0.070, -0.026] | -0.053..-0.041 | -0.046..-0.043 | -0.046..-0.043 |
| VCC2020-ja-intra | 0.885 | ECAPA | 0.914 | -0.029 | [-0.042, -0.014] | 0.0008 (0.0008) | [-0.062, +0.008] | -0.036..-0.026 | -0.033..-0.028 | -0.043..-0.019 |
| VCC2020-ja-intra | 0.885 | ResNet34 | 0.913 | -0.028 | [-0.041, -0.013] | 0.0001 (0.0004) | [-0.058, +0.007] | -0.035..-0.025 | -0.029..-0.026 | -0.042..-0.021 |
| VCC2020-ja-intra | 0.885 | x-vector | 0.917 | -0.033 | [-0.043, -0.022] | 0.0001 (0.0004) | [-0.063, -0.005] | -0.039..-0.029 | -0.037..-0.028 | -0.037..-0.029 |

Panel C tie rate and missing rate (share of within-condition pairs where panel B or C had no rating of one system).

| Data set | pairs | panel-C tie rate | missing rate |
|-|-|-|-|
| VCC2020-en-cross | 9072 | 0.150 | 0.107 |
| VCC2020-en-intra | 7440 | 0.193 | 0.017 |
| VCC2020-ja-cross | 9072 | 0.184 | 0.161 |
| VCC2020-ja-intra | 7440 | 0.193 | 0.034 |

### Circular vs independent selection with the same panels B and C
Pairs selected by the pooled panel (A+B+C, circular) vs by panel A only (independent); panel B decision and panel C reference unchanged. Ties 0.5 = panel C ties kept and scored 0.5 for every judge (independent selection).

| Data set | pairs selected per split (circular) | A(B) circular / independent | GE2E circular / independent | ECAPA circular / independent | ResNet34 circular / independent | x-vector circular / independent | A(B) ties 0.5 | GE2E ties 0.5 | ECAPA ties 0.5 | ResNet34 ties 0.5 | x-vector ties 0.5 |
|-|-|-|-|-|-|-|-|-|-|-|-|
| VCC2020-en-cross | 1515 | 0.907 / 0.697 | 0.858 / 0.759 | 0.907 / 0.786 | 0.888 / 0.775 | 0.830 / 0.749 | 0.672 | 0.726 | 0.750 | 0.740 | 0.717 |
| VCC2020-en-intra | 2662 | 0.946 / 0.903 | 0.947 / 0.937 | 0.942 / 0.932 | 0.937 / 0.929 | 0.925 / 0.924 | 0.881 | 0.913 | 0.909 | 0.906 | 0.901 |
| VCC2020-ja-cross | 1531 | 0.919 / 0.729 | 0.856 / 0.786 | 0.877 / 0.794 | 0.885 / 0.803 | 0.841 / 0.771 | 0.697 | 0.746 | 0.753 | 0.760 | 0.733 |
| VCC2020-ja-intra | 2349 | 0.943 / 0.885 | 0.949 / 0.929 | 0.929 / 0.914 | 0.927 / 0.913 | 0.936 / 0.917 | 0.864 | 0.905 | 0.891 | 0.890 | 0.894 |

### All within-condition pairs binned by the panel-A gap |dA| (bins from panel A only; panel C judges)

| Data set | bin | pairs per split | share selected by A | A(B) | GE2E | ECAPA | ResNet34 | x-vector |
|-|-|-|-|-|-|-|-|-|
| VCC2020-en-cross | [0,0.1) | 1478.2 | 0.0 | 0.58 | 0.618 | 0.635 | 0.629 | 0.598 |
| VCC2020-en-cross | [0.1,0.2) | 1292.7 | 0.0 | 0.584 | 0.619 | 0.64 | 0.634 | 0.602 |
| VCC2020-en-cross | [0.2,0.3) | 1180.4 | 0.0 | 0.593 | 0.633 | 0.653 | 0.648 | 0.611 |
| VCC2020-en-cross | >=0.3 | 2545.5 | 0.161 | 0.636 | 0.687 | 0.71 | 0.702 | 0.668 |
| VCC2020-en-intra | [0,0.1) | 1436.3 | 0.0 | 0.643 | 0.701 | 0.703 | 0.689 | 0.66 |
| VCC2020-en-intra | [0.1,0.2) | 1067.3 | 0.0 | 0.668 | 0.721 | 0.718 | 0.709 | 0.687 |
| VCC2020-en-intra | [0.2,0.3) | 879.6 | 0.0 | 0.705 | 0.758 | 0.755 | 0.748 | 0.729 |
| VCC2020-en-intra | >=0.3 | 2466.5 | 0.436 | 0.837 | 0.877 | 0.873 | 0.87 | 0.86 |
| VCC2020-ja-cross | [0,0.1) | 1208.6 | 0.0 | 0.592 | 0.621 | 0.639 | 0.635 | 0.61 |
| VCC2020-ja-cross | [0.1,0.2) | 1026.3 | 0.0 | 0.594 | 0.624 | 0.642 | 0.638 | 0.615 |
| VCC2020-ja-cross | [0.2,0.3) | 982.1 | 0.0 | 0.607 | 0.636 | 0.655 | 0.652 | 0.628 |
| VCC2020-ja-cross | >=0.3 | 2430.5 | 0.134 | 0.658 | 0.699 | 0.713 | 0.715 | 0.688 |
| VCC2020-ja-intra | [0,0.1) | 1386.3 | 0.0 | 0.607 | 0.655 | 0.661 | 0.662 | 0.651 |
| VCC2020-ja-intra | [0.1,0.2) | 1021.0 | 0.0 | 0.636 | 0.688 | 0.69 | 0.688 | 0.681 |
| VCC2020-ja-intra | [0.2,0.3) | 863.2 | 0.0 | 0.667 | 0.725 | 0.719 | 0.717 | 0.716 |
| VCC2020-ja-intra | >=0.3 | 2426.0 | 0.348 | 0.808 | 0.859 | 0.844 | 0.843 | 0.847 |

## R2-2. Pooled within-condition rank association (alternative to the Fisher-z mean L3)
Ranks of the listener share and of the score within each condition, centred per condition, pooled over conditions (Pearson r of the centred ranks). No condition had an undefined correlation.

| Data set | GE2E | ECAPA | ResNet34 | x-vector |
|-|-|-|-|-|
| VCC2018-HUB | 0.563 | 0.634 | 0.623 | 0.717 |
| VCC2018-SPO | 0.676 | 0.684 | 0.701 | 0.702 |
| VCC2020-en-cross | 0.600 | 0.687 | 0.659 | 0.495 |
| VCC2020-en-intra | 0.808 | 0.801 | 0.774 | 0.701 |
| VCC2020-ja-cross | 0.590 | 0.678 | 0.679 | 0.541 |
| VCC2020-ja-intra | 0.801 | 0.792 | 0.787 | 0.736 |

## R2-3. VCC 2018 with all four encoders on the same 12 sentences
L3 and agreement on full-panel resolved pairs with target scores from all 35 sentences vs the same 12 sentences used for ECAPA. ECAPA has 12 sentences in both columns.

| Data set | Encoder | L3 (35 / 12) | resolved-pair agreement (35 / 12) | n resolved |
|-|-|-|-|-|
| VCC2018-HUB | GE2E | 0.575 / 0.577 | 0.857 / 0.862 | 1372 |
| VCC2018-HUB | ECAPA | 0.641 / 0.641 | 0.888 / 0.888 | 1372 |
| VCC2018-HUB | ResNet34 | 0.629 / 0.630 | 0.886 / 0.888 | 1372 |
| VCC2018-HUB | x-vector | 0.729 / 0.721 | 0.932 / 0.931 | 1372 |
| VCC2018-SPO | GE2E | 0.707 / 0.707 | 0.928 / 0.928 | 319 |
| VCC2018-SPO | ECAPA | 0.712 / 0.712 | 0.925 / 0.925 | 319 |
| VCC2018-SPO | ResNet34 | 0.731 / 0.739 | 0.922 / 0.925 | 319 |
| VCC2018-SPO | x-vector | 0.758 / 0.768 | 0.931 / 0.937 | 319 |

## R2-4. RQ3 robustness
The LMMs were fitted by maximum likelihood (reml=False). The AIC column of Table III comes from OLS models with system and target fixed effects (ML by construction). LOSO R2 below standardises predictors within each training fold (R1 standardised on all cells). The 5-RE model is a Bayesian binomial mixed model (variational Bayes, statsmodels BinomialBayesMixedGLM) on all VCC 2018 trials with random intercepts for listener, system, source, target and cell (posterior mean (posterior SD); VB posterior SDs tend to be too small). Odds ratios: exp(beta) per 1 SD from the R1 GLM with system and target fixed effects and system-clustered SE.

| Encoder | LOSO R2 fold-standardised m1 / m2 / m3 / m4 | 5-RE: target score | 5-RE: source score | 5-RE: abs dF0 median | 5-RE: MOS | GLM OR abs dF0 [95% CI] | GLM OR MOS [95% CI] |
|-|-|-|-|-|-|-|-|
| GE2E | 0.412 / 0.399 / 0.457 / 0.482 | +0.655 (0.032) | -0.058 (0.029) | -0.454 (0.037) | +0.325 (0.031) | 0.68 [0.58, 0.81] | 1.36 [1.14, 1.61] |
| ECAPA | 0.371 / 0.347 / 0.470 / 0.501 | +0.782 (0.030) | +0.010 (0.030) | -0.501 (0.037) | +0.313 (0.030) | 0.66 [0.56, 0.78] | 1.35 [1.19, 1.53] |
| ResNet34 | 0.381 / 0.330 / 0.481 / 0.492 | +0.949 (0.030) | +0.016 (0.031) | -0.498 (0.037) | +0.220 (0.031) | 0.65 [0.55, 0.77] | 1.29 [1.12, 1.49] |
| x-vector | 0.426 / 0.422 / 0.488 / 0.530 | +0.686 (0.033) | -0.163 (0.029) | -0.479 (0.038) | +0.293 (0.031) | 0.65 [0.56, 0.76] | 1.37 [1.18, 1.61] |

## R2-5. Abstention thresholds
Within-data validation on 2020 EN intra: 200 random halves of conditions; the smallest delta giving >=97% agreement on the listener-resolved pairs of one half is applied to the other half. Coverage of all pairs = share of ALL within-condition candidate pairs that the R1 threshold (chosen on 2020 EN intra) would decide.

| Encoder | held-out accuracy mean [5th, 95th pct] | held-out coverage of resolved pairs | coverage of all pairs (VCC2018-HUB / VCC2018-SPO / VCC2020-en-cross / VCC2020-en-intra / VCC2020-ja-cross / VCC2020-ja-intra) |
|-|-|-|-|
| GE2E | 0.970 [0.951, 0.985] | 0.925 | 0.833 / 0.906 / 0.854 / 0.814 / 0.854 / 0.814 |
| ECAPA | 0.970 [0.953, 0.986] | 0.889 | 0.728 / 0.826 / 0.749 / 0.763 / 0.749 / 0.763 |
| ResNet34 | 0.969 [0.951, 0.984] | 0.855 | 0.678 / 0.790 / 0.701 / 0.701 / 0.701 / 0.701 |
| x-vector | 0.973 [0.955, 0.991] | 0.705 | 0.650 / 0.693 / 0.482 / 0.537 / 0.482 / 0.537 |

## R2-6. Implementation record (read from the analysis environment)
- ECAPA: speechbrain/spkrec-ecapa-voxceleb, Hugging Face revision 0f99f2d0ebe89ac095bcc5903c4dd8f72b367286
- x-vector: speechbrain/spkrec-xvect-voxceleb, Hugging Face revision 56895a2df401be4150a159f3a1c653f00051d477
- ResNet34: Wespeaker/wespeaker-voxceleb-resnet34, voxceleb_resnet34.onnx (SHA-256 prefix 9FEA6516D7AD6BF0)
- GE2E: resemblyzer VoiceEncoder with packaged weights; preprocess_wav (resemblyzer silence trimming and loudness normalisation)
- Package versions: numpy 2.4.6, pandas 2.3.3, scipy 1.17.1, statsmodels 0.14.6, torch 2.12.0, torchaudio 2.11.0+cpu, speechbrain 1.1.2, resemblyzer 0.1.4, onnxruntime 1.32.0, librosa 0.11.0, transformers 5.9.0
- VCC 2018 SFX: not re-linked in this revision; the released listening-test files give only the label VCC2SFX [no new metadata check was done].
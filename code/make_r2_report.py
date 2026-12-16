"""Writes results/R2_additional_analyses.md from r2_*.json and r2b.json"""
import json, os, importlib.metadata as m
R = os.path.join(os.path.dirname(__file__), "..", "results")
J = lambda n: json.load(open(os.path.join(R, n)))
V = {}
for p in ['numpy', 'pandas', 'scipy', 'statsmodels', 'torch', 'torchaudio', 'speechbrain', 'resemblyzer', 'onnxruntime', 'librosa', 'praat-parselmouth', 'transformers']:
    try: V[p] = m.version(p)
    except Exception: pass
EN = {'ge2e': 'GE2E', 'ecapa': 'ECAPA', 'wespeaker': 'ResNet34', 'xvector': 'x-vector'}
o = ['# R2 additional analyses (post hoc; not in the analysis plan c45635c)', '',
     'All analyses below respond to review R2. They were run with analysis_r2.py (100 random three-way listener splits x 3 rotations = 300 panel assignments per data set) and analysis_r2b.py. Panel A selects pairs (z-test on smoothed shares, |z|>1.96), panel B is the listener decision, panel C is the reference. Agreement is pooled over all evaluated pairs in all splits (weighted by pair evaluations, not averaged per split). Ties in panel B count 0.5; ties in panel C are excluded (main) or counted 0.5 for every judge (sensitivity); missing encoder scores count 0.5. The 300 splits are not treated as independent samples; uncertainty comes from resampling conditions (and systems).', '']
labels = {'vcc2020': 'VCC 2020, listener IDs as released', 'vcc2018': 'VCC 2018 (SFX trials excluded)', 'vcc2020u': 'VCC 2020, one token per person (sensitivity, smaller panels)'}
for pre in ['vcc2020', 'vcc2018', 'vcc2020u']:
    r = J(f'r2_{pre}.json')
    o += [f'## R2-1. Held-out comparison: {labels[pre]}', '',
          'Delta = A(panel B) - A(encoder); negative = encoder more consistent with panel C. p = two-sided condition-bootstrap p, 2*min(P(d<=0),P(d>=0)), 10,000 resamples, floor 1e-4; Holm over the four centroid encoders within data set. CIs are unadjusted percentile intervals. Crossed CI = 2,000 joint resamples of conditions and systems (pair weight = w_cond x w_sys_i x w_sys_j). LOO = range of Delta when one system / source / target speaker is left out.', '',
          '| Data set | A(panel B) | Encoder | A(enc) | Delta | 95% CI (conditions) | p (Holm) | 95% CI (crossed) | LOO system | LOO source | LOO target |', '|-|-|-|-|-|-|-|-|-|-|-|']
    for ds, x in r.items():
        lo = x['loo_delta_range']
        for e in EN:
            s = x['scores']['cent_' + e]; k = 'cent_' + e
            o.append(f"| {ds} | {x['A_human']:.3f} | {EN[e]} | {s['A']:.3f} | {s['delta']:+.3f} | [{s['ci_cond_10k'][0]:+.3f}, {s['ci_cond_10k'][1]:+.3f}] | {s['p_cond_10k']:.4f} ({s['p_holm_10k']:.4f}) | [{s['ci_crossed'][0]:+.3f}, {s['ci_crossed'][1]:+.3f}] | {lo['system'][k][0]:+.3f}..{lo['system'][k][1]:+.3f} | {lo['source'][k][0]:+.3f}..{lo['source'][k][1]:+.3f} | {lo['target'][k][0]:+.3f}..{lo['target'][k][1]:+.3f} |")
    o += ['', 'Panel C tie rate and missing rate (share of within-condition pairs where panel B or C had no rating of one system).', '', '| Data set | pairs | panel-C tie rate | missing rate |', '|-|-|-|-|']
    for ds, x in r.items():
        o.append(f"| {ds} | {x['pairs_total']} | {x['panelC_tie_rate']:.3f} | {x['missing_rate']:.3f} |")
    o += ['', '### Circular vs independent selection with the same panels B and C',
          'Pairs selected by the pooled panel (A+B+C, circular) vs by panel A only (independent); panel B decision and panel C reference unchanged. Ties 0.5 = panel C ties kept and scored 0.5 for every judge (independent selection).', '',
          '| Data set | pairs selected per split (circular) | A(B) circular / independent | ' + ' | '.join(f'{EN[e]} circular / independent' for e in EN) + ' | A(B) ties 0.5 | ' + ' | '.join(f'{EN[e]} ties 0.5' for e in EN) + ' |',
          '|' + '-|' * (3 + 2 * len(EN) + 1)]
    for ds, x in r.items():
        c = x['circular_same_panels']; t = x['ties_as_half']
        o.append(f"| {ds} | {c['pairs_selected_mean']:.0f} | {c['A_human']:.3f} / {x['A_human']:.3f} | " + ' | '.join(f"{c['cent_' + e]:.3f} / {x['scores']['cent_' + e]['A']:.3f}" for e in EN) + f" | {t['A_human']:.3f} | " + ' | '.join(f"{t['cent_' + e]:.3f}" for e in EN) + ' |')
    o += ['', '### All within-condition pairs binned by the panel-A gap |dA| (bins from panel A only; panel C judges)', '',
          '| Data set | bin | pairs per split | share selected by A | A(B) | ' + ' | '.join(EN.values()) + ' |', '|-|-|-|-|-|' + '-|' * len(EN)]
    for ds, x in r.items():
        b = x['all_pairs_by_panelA_gap']
        for i, bn in enumerate(b['bins']):
            o.append(f"| {ds} | {bn} | {b['n_per_split'][i]} | {b['selected_share'][i]} | {b['human'][i]} | " + ' | '.join(str(b['cent_' + e][i]) for e in EN) + ' |')
    if pre == 'vcc2020':
        o += ['', '### Embedding computed on the presented stimuli (VCC 2020)',
              'exact = mean trial-level cosine between the presented converted file and the presented reference file, aggregated per cell over the fixed stimulus list (responses not used). Cross-lingual: exactEN = English references only, exactL2 = other-language references only. Cells show A / Delta (condition-bootstrap p).', '',
              '| Data set | Encoder | centroid | exact | exactEN | exactL2 |', '|-|-|-|-|-|-|']
        for ds, x in r.items():
            S = x['scores']
            f = lambda k: (f"{S[k]['A']:.3f} / {S[k]['delta']:+.3f} ({S[k]['p_cond_10k']:.4f})" if k in S else '-')
            for e in EN:
                o.append(f"| {ds} | {EN[e]} | {f('cent_' + e)} | {f('exact_' + e)} | {f('exactEN_' + e)} | {f('exactL2_' + e)} |")
    o.append('')
b = J('r2b.json')
o += ['## R2-2. Pooled within-condition rank association (alternative to the Fisher-z mean L3)',
      'Ranks of the listener share and of the score within each condition, centred per condition, pooled over conditions (Pearson r of the centred ranks). No condition had an undefined correlation.', '',
      '| Data set | ' + ' | '.join(EN.values()) + ' |', '|-|' + '-|' * 4]
for ds, x in b['pooled_within_rank'].items():
    o.append(f'| {ds} | ' + ' | '.join(f"{x[e]:.3f}" for e in EN) + ' |')
o += ['', '## R2-3. VCC 2018 with all four encoders on the same 12 sentences',
      'L3 and agreement on full-panel resolved pairs with target scores from all 35 sentences vs the same 12 sentences used for ECAPA. ECAPA has 12 sentences in both columns.', '',
      '| Data set | Encoder | L3 (35 / 12) | resolved-pair agreement (35 / 12) | n resolved |', '|-|-|-|-|-|']
for ds, x in b['vcc2018_12sentences'].items():
    for e in EN:
        a = x['e_' + e]; c = x['e12_' + e]
        o.append(f"| {ds} | {EN[e]} | {a['L3']:.3f} / {c['L3']:.3f} | {a['decision_agreement_resolved']:.3f} / {c['decision_agreement_resolved']:.3f} | {a['n_resolved']} |")
o += ['', '## R2-4. RQ3 robustness',
      'The LMMs were fitted by maximum likelihood (reml=False). The AIC column of Table III comes from OLS models with system and target fixed effects (ML by construction). LOSO R2 below standardises predictors within each training fold (R1 standardised on all cells). The 5-RE model is a Bayesian binomial mixed model (variational Bayes, statsmodels BinomialBayesMixedGLM) on all VCC 2018 trials with random intercepts for listener, system, source, target and cell (posterior mean (posterior SD); VB posterior SDs tend to be too small). Odds ratios: exp(beta) per 1 SD from the R1 GLM with system and target fixed effects and system-clustered SE.', '',
      '| Encoder | LOSO R2 fold-standardised m1 / m2 / m3 / m4 | 5-RE: target score | 5-RE: source score | 5-RE: abs dF0 median | 5-RE: MOS | GLM OR abs dF0 [95% CI] | GLM OR MOS [95% CI] |', '|-|-|-|-|-|-|-|-|']
for e in EN:
    x = b['rq3_r2'][e]; g = x['bayes_glmm_5re']; L = x['loso_r2_fold_standardised']; orr = x['glm_odds_ratio_ci']
    f = lambda k: f"{g[k][0]:+.3f} ({g[k][1]:.3f})"
    o.append(f"| {EN[e]} | {L['m1']:.3f} / {L['m2']:.3f} / {L['m3']:.3f} / {L['m4']:.3f} | {f('z_e_' + e)} | {f('z_s_' + e)} | {f('z_df0')} | {f('z_mos')} | {orr['z_df0'][0]:.2f} [{orr['z_df0'][1]:.2f}, {orr['z_df0'][2]:.2f}] | {orr['z_mos'][0]:.2f} [{orr['z_mos'][1]:.2f}, {orr['z_mos'][2]:.2f}] |")
ks = list(b['threshold_coverage_all_pairs']['ge2e'].keys())
o += ['', '## R2-5. Abstention thresholds',
      'Within-data validation on 2020 EN intra: 200 random halves of conditions; the smallest delta giving >=97% agreement on the listener-resolved pairs of one half is applied to the other half. Coverage of all pairs = share of ALL within-condition candidate pairs that the R1 threshold (chosen on 2020 EN intra) would decide.', '',
      '| Encoder | held-out accuracy mean [5th, 95th pct] | held-out coverage of resolved pairs | coverage of all pairs (' + ' / '.join(ks) + ') |', '|-|-|-|-|']
for e in EN:
    c = b['threshold_cv_en_intra'][e]; a = b['threshold_coverage_all_pairs'][e]
    o.append(f"| {EN[e]} | {c['heldout_accuracy_mean']:.3f} [{c['heldout_accuracy_p5_p95'][0]:.3f}, {c['heldout_accuracy_p5_p95'][1]:.3f}] | {c['heldout_coverage_mean']:.3f} | " + ' / '.join(f'{a[k]:.3f}' for k in ks) + ' |')
o += ['', '## R2-6. Implementation record (read from the analysis environment)',
      '- ECAPA: speechbrain/spkrec-ecapa-voxceleb, Hugging Face revision 0f99f2d0ebe89ac095bcc5903c4dd8f72b367286',
      '- x-vector: speechbrain/spkrec-xvect-voxceleb, Hugging Face revision 56895a2df401be4150a159f3a1c653f00051d477',
      '- ResNet34: Wespeaker/wespeaker-voxceleb-resnet34, voxceleb_resnet34.onnx (SHA-256 prefix 9FEA6516D7AD6BF0)',
      '- GE2E: resemblyzer VoiceEncoder with packaged weights; preprocess_wav (resemblyzer silence trimming and loudness normalisation)',
      '- Package versions: ' + ', '.join(f'{k} {v}' for k, v in V.items()),
      '- VCC 2018 SFX: not re-linked in this revision; the released listening-test files give only the label VCC2SFX [no new metadata check was done].']
open(os.path.join(R, 'R2_additional_analyses.md'), 'w', encoding='utf-8', newline='\n').write('\n'.join(o))
print(len(o), V)

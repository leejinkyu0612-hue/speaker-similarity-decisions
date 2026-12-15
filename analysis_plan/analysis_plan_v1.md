# Analysis plan v1 — speaker-embedding similarity vs. listener identity judgements (fixed 2026-12-15, before computing any embedding–listener agreement)

Status at fixing time: listening-test files of VCC2018 and VCC2020 were downloaded and parsed only to verify column coding against the official VCC2018 summary (response 1 = different-sure, 2 = different-not sure, 3 = same-not sure, 4 = same-sure; official "Score" = share of 3+4, reproduced for HUB to-target). Speaker embeddings for VCC2020 stimuli were being extracted. No agreement statistic between embeddings and listeners had been computed.

## Data
- D1 VCC2018 (CC BY 4.0): HUB and SPOKE tasks. Unit = cell (system x source speaker x target speaker). Listener score h = share of "same" (3,4) in to-target similarity trials of the cell. Systems = all converted systems including baseline B01 (natural S00/T00 excluded from agreement analyses; used only as sanity anchors). Embedding score = mean over the cell's 35 converted utterances of cosine(utterance, target centroid), target centroid = mean of L2-normalised embeddings of the target speaker's reference utterances (vcc2018_database_reference). Source score = same with source centroid (vcc2018_database_evaluation).
- D2 VCC2020 (listening results CC BY 4.0; audio ODbL): task1 (intra-lingual) primary, task2 (cross-lingual) secondary; English listeners primary, Japanese listeners secondary. Unit = trial (converted file, reference file, listener, response) and cell (team x source x target). Embedding score at trial level = cosine(converted file, the exact reference file presented); at cell level = cosine to the target centroid of all reference files of that target.

## Encoders (fixed)
GE2E (Resemblyzer), ECAPA-TDNN (SpeechBrain spkrec-ecapa-voxceleb), ResNet34 (WeSpeaker voxceleb_resnet34 ONNX), x-vector TDNN (SpeechBrain spkrec-xvect-voxceleb). 16 kHz mono, no fine-tuning.

## RQ1 agreement by level
- L1 system level: Spearman rho between system mean h and system mean embedding score (pooled over cells).
- L2 pooled cell level: Spearman rho over all cells.
- L3 within-condition: Spearman rho computed across systems within each (source, target) pair, then averaged (Fisher z) over pairs; secondary: within target speaker.
- 95% CIs: 2,000 bootstrap resamples of listeners (D1: trials within cell when listener IDs are not linkable; D2: listeners).
- Noise ceiling: random split of listeners into halves (200 repetitions), rho between half-scores at the same level, Spearman–Brown corrected. Report embedding rho / ceiling.
- Hypothesis H1 (directional): L3 < L2 for every encoder.

## RQ2 decision agreement (within condition)
- For each condition and each pair of systems (i, j): listener difference is "resolved" if the 95% bootstrap CI of h_i − h_j excludes 0.
- Agreement = share of resolved pairs where sign(embedding difference) = sign(listener difference). Also top-1 agreement and regret = max_j h_j − h_(embedding top-1).
- Abstention rule: embedding decides only if |Δembedding| ≥ δ, δ ∈ {0, 0.01, 0.02, 0.03, 0.05}; report coverage and accuracy. Reference: half-split listener decision agreement.
- H2: agreement on resolved pairs is below the listener half-split agreement for every encoder.

## RQ3 residual factors (pre-specified)
- D1 cell model: logit(h, with 0.5/n smoothing) ~ z(target embedding score) + z(source embedding score) + z(|log duration ratio|) + z(|ΔF0 median, semitones|) + z(ΔF0 range) + z(MOS) + cross-gender + task + (1|target) + (1|system); linear mixed model (statsmodels MixedLM, groups = system, variance component = target).
- Duration ratio = active-speech duration of converted utterance / same sentence by target speaker (energy-based trimming), averaged over the cell. F0 by WORLD/DIO-StoneMask or YIN on voiced frames.
- Comparison: model with embedding only vs + source score vs + prosody vs + MOS; ΔAIC and leave-one-system-out R².
- Exploratory (labelled): pause-ratio difference, encoder ensembles, D2 cross-lingual.
- H3: source embedding score is negatively associated with h after controlling for target score.

## Robustness
Binary vs 4-point mean coding; HUB vs SPOKE; intra vs cross; English vs Japanese listeners; centroid vs trial reference; each encoder separately.

## Reporting
All results reported regardless of direction. Post-hoc analyses labelled. No causal claims.

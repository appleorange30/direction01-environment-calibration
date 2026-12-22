# Reproducibility archive — Direction 01

This folder contains the runnable analysis scripts, summary JSON outputs and manuscript source text for the initial submission:

**Environmental context imposes a steep calibration boundary on multi-class motor-imagery decoding**

## Data used

- OpenNeuro ds007221 v1.0.3, DOI 10.18112/openneuro.ds007221.v1.0.3: Graz subcohort (14 participants) and the two-class MI part of the SSMVEP-MI subcohort (22 participants).
- OpenNeuro ds003810 v2.0.2, DOI 10.18112/openneuro.ds003810.v2.0.2: previously analysed 10-participant low-channel pilot (reported only as a reference).
- BCI Competition IV dataset 2a, obtained through MOABB v1.7.2 (9 participants, two sessions).

The large source EEG/derivative files and the intermediate covariance caches (graz_tangent.npz, ssmvep_tangent.npz, bcic_tangent.npz) are not included. They are rebuilt by the scripts from public source data. The original analysis used absolute Windows paths; adjust the BASE/D path constants at the top of each script to your own working directory.

## Analysis sequence (scripts in code/)

1. Download the OpenNeuro derivatives. download_graz_resume.py (with graz_manifest2.json) and download_extra.py / resume_ssmvep.py (with extra_manifest.json) use the URLs present in the manifest; signed URLs expire, so refresh them through the OpenNeuro GraphQL API if needed. download_bcic.py fetches BCIC IV 2a through MOABB.
2. prepare_graz_features.py: 0–4 s window, per-channel standardization, 4th-order zero-phase Butterworth 8–30 Hz, clip ±8 SD, covariance with 10% shrinkage toward a scaled identity; saves graz_feat/*.npz.
3. compute_graz_tangent.py: Euclidean alignment to the identity separately for each recording, tangent map at identity (off-diagonal √2), 1,830 features; saves graz_tangent.npz.
4. graz_main_analysis.py: 5-fold CV, both cross-environment directions, no-EA baseline, LOSO comparators; graz_calibration_analysis.py: k = 0/5/10/20/30/40 per class, 20 stratified random splits; graz_loso_analysis.py: LOSO arrays; graz_classwise.py: confusion matrices; save_classset_results.py: 2- and 3-class subset sensitivity.
5. prepare_ssmvep.py + ssmvep_main_analysis.py: 22 complete SSMVEP-MI pairs, left/right MI only.
6. prepare_bcic_direct.py + bcic_main_analysis.py + bcic_calibration_analysis.py + bcic_classwise.py: 22-channel BCIC IV 2a (2 sessions × 288 trials; 4 classes).
7. make_results_summary.py: summary JSON, bootstrap CIs, Wilcoxon tests, BH q. export_results_csv.py: participant-level CSVs. more_summaries.py: auxiliary CIs printed to more_summaries_stdout.txt.
8. make_fig1.py ... make_fig5.py and make_supp_figs.py: figure source. make_supp_xlsx.py: Excel workbook.
9. build_manuscript_jne.py, build_supplementary_docx.py and build_cover_letter.py: Word files (run with python-docx); the office conversion tool then produced PDFs.

## Key implementation choices

- Random state for PCA: 0. StratifiedKFold shuffle: random_state=0. PCA n_components=50 fixed for all cohorts/budgets. LDA solver='lsqr', shrinkage='auto'.
- Euclidean alignment uses the unlabelled target covariance distribution; no target labels enter alignment or normalization. This is transductive, label-free evaluation, not zero-target-data evaluation.
- Graz calibration RNG: numpy default_rng(1000 + 10*subject_index + source_direction). BCIC calibration RNG: default_rng(100*subject_index + source_direction + 77). For k>0, 20 stratified subsamplings were averaged.
- Bootstrap CIs: percentile bootstrap over participants; the main summary JSON uses seed 34 (20,000 resamples) in make_results_summary.py. Class-subset CIs use separate draws in more_summaries.py; small Monte Carlo differences in the last decimal place are expected.
- P values: two-sided paired Wilcoxon signed-rank; calibration P values from the five comparisons against k=0 use Benjamini–Hochberg q.
- Accuracy equals balanced accuracy because class counts were balanced within recordings.
- Data are from the dataset-provided derivatives (60 channels, 250 Hz, already high-pass/notch filtered and common-average referenced). We did not run ICA or a new artifact rejection.

## Results files

- results/graz_main_results.json: participant-level primary accuracies.
- results/graz_calibration_results.json: participant × direction × k accuracies and split SDs.
- results/graz_loso_results.json: LOSO comparators.
- results/graz_classset_results.json: class-subset sensitivity.
- results/graz_classwise.json: within/cross confusion matrices.
- results/bcic_*.json, results/ssmvep_main_results.json: external cohort results.
- results/results_summary.json: canonical summary values.
- Tables/S*.csv (delivered with the manuscript) and Direction01_Supplementary_Data_S1.xlsx: source data binder.

## Provenance notes

- ds007221 README describes Scene 1 as simulated hospital ward and Scene 2 as the shielded laboratory, with counterbalanced order. The recordings.tsv available in the version downloaded did not have an environment-order field; order was not modelled.
- The SSMVEP-MI cohort was restricted to left/right MI event values 1 and 2 (action observation excluded). Its 22 participants form a separate participant group from the 14 Graz participants.
- ds003810 pilot values are quoted from a prior analysis and were not re-analysed here; they are not used for environmental inference.
- Reference metadata were retrieved from Crossref and DataCite (crossref_candidates.json) and checked against the DOI records.

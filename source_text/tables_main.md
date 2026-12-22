# Main tables

TABLE1
Table 1. Datasets and cohorts.
Cohort | Source | n | EEG channels | Sampling (Hz) | Classes | Role
Graz | OpenNeuro ds007221 v1.0.3 | 14 | 60 | 250 | Left hand, right hand, feet, rest (4) | Primary; paired ward/laboratory
SSMVEP-MI | OpenNeuro ds007221 v1.0.3 | 22 | 60 | 250 | Left hand, right hand (2; MI only) | Exploratory replication; paired ward/laboratory
BCIC IV 2a | BCI Competition IV (via MOABB) | 9 | 22 | 250 | Left hand, right hand, feet, tongue (4) | Session-shift comparator
Low-channel pilot | OpenNeuro ds003810 v2.0.2 | 10 | 15 | 125 | MI vs rest (2) | Prior methods pilot; not used for environment inference

TABLE2
Table 2. Within-participant decoding accuracy in the four-class Graz cohort (n = 14; chance 25%).
Evaluation | Accuracy (%), mean ± s.d. | Loss vs within-environment (pp) [95% CI] | P
Within environment (5-fold CV) | 56.0 ± 16.9 | reference | —
Cross environment, EA | 31.7 ± 6.3 | 24.2 [16.4–31.8] | 0.0006
Cross environment, no EA | 25.7 ± 2.1 | 30.24 [21.98–38.17] | 0.00012
Same environment, LOSO | 41.34 ± 9.58 | 14.61 [9.67–19.38] | 0.00061

TABLE3
Table 3. Calibration-budget recovery of the four-class Graz environment gap (n = 14).
k per class | Total labels | Accuracy (%), mean ± s.d. | 95% CI | Recovery (%) | P vs k=0 | q (BH)
0 | 0 | 31.7 ± 6.3 | 28.5–34.9 | 0.0 | — | —
5 | 20 | 35.3 ± 7.8 | 31.4–39.3 | 14.7 | 0.0419 | 0.0419
10 | 40 | 39.6 ± 11.0 | 34.2–45.2 | 32.4 | 0.00403 | 0.00504
20 | 80 | 45.0 ± 13.5 | 38.2–51.8 | 54.7 | 0.000854 | 0.00142
30 | 120 | 48.0 ± 14.6 | 40.7–55.4 | 67.3 | 0.000610 | 0.00142
40 | 160 | 51.1 ± 15.4 | 43.3–58.8 | 79.9 | 0.000366 | 0.00142

TABLE4
Table 4. Class-set and cohort comparisons of the within−cross accuracy gap.
Cohort / class set | n | Chance (%) | Within (%) | Cross, EA (%) | Gap (pp) [95% CI] | P
Graz, 4 classes | 14 | 25 | 56.0 | 31.7 | 24.2 [16.4–31.8] | 0.0006
Graz, left/right/feet | 14 | 33.3 | 62.7 | 47.8 | 14.9 [8.86–21.18]* | 0.00305
Graz, left/right | 14 | 50 | 70.5 | 63.6 | 6.9 [2.65–10.84]* | 0.0134
SSMVEP-MI, left/right | 22 | 50 | 68.7 | 64.0 | 4.7 [1.32–8.09] | 0.0093
BCIC IV 2a, 4 classes (session shift) | 9 | 25 | 65.8 | 63.6 | 2.2 [0.54–4.03]* | 0.0547

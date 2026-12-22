# Data sources

No source EEG data are redistributed in this repository. The following public datasets were used.

| Cohort | Source | Version | DOI |
|---|---|---|---|
| Graz (primary) | OpenNeuro ds007221 | 1.0.3 | https://doi.org/10.18112/openneuro.ds007221.v1.0.3 |
| SSMVEP-MI (exploratory replication) | OpenNeuro ds007221 | 1.0.3 | https://doi.org/10.18112/openneuro.ds007221.v1.0.3 |
| Low-channel pilot reference | OpenNeuro ds003810 | 2.0.2 | https://doi.org/10.18112/openneuro.ds003810.v2.0.2 |
| BCIC IV 2a session comparator | BCI Competition IV via MOABB 1.7.2 | — | https://doi.org/10.3389/fnins.2012.00055 |

The OpenNeuro contributions require the citations listed in the dataset README and the DataCite records; see the manuscript reference list. Dataset licensing terms should be checked with the source records.

## Expected local files

The 60-channel, 250-Hz ds007221 derivative .mat files are MATLAB v7.3/HDF5 files with arrays data, label, fs. The Graz filenames are S01S1.mat ... S14S2.mat; SSMVEP-MI files are in a separate derivatives folder and are read as S01S1...S22S2 after restricting to MI event labels 1–2. BCIC files are the four-class 2a MATLAB files from the competition.

The scripts in code/ download these files (refresh signed URLs via the OpenNeuro GraphQL API where needed) and write intermediate covariance caches. Those caches can be removed after regeneration.

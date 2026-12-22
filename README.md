# Rattle research checkpoint

**Local bootstrap reproducibility and fixed-contract repair verification (R001–R026)**

[Jason Ramsamooj](https://orcid.org/0009-0002-1046-6501) · Independent researcher · Technical report 1.0 · Unreviewed · 22 December 2026

[Paper (PDF)](Rattle-Ramsamooj.pdf) · [Paper (Markdown)](Rattle-Ramsamooj.md) · [Results (CSV)](results.csv) · [Evidence audit](AUDIT.md)

A correct program and an incorrect program can both fail a verification command. How can we tell whether the code violated its contract or the verifier never reached the question?

In this study, a correct program initially failed because the runner supplied no proof. A second attempt at automation failed while importing a module. After resolving the setup, we kept one contract and one proof registration fixed across four cases. The only source change between the last two was a single digit.

## Cite the report

Ramsamooj, Jason (2026). *Rattle Research Checkpoint: Local Bootstrap Reproducibility and Fixed-Contract Repair Verification (R001–R026)*. Zenodo, version 1, published 23 December 2026. [https://doi.org/10.5281/zenodo.25546912](https://doi.org/10.5281/zenodo.25546912)

Use the DOI above for this version. The [all-versions DOI](https://doi.org/10.5281/zenodo.25546911) points to the latest release on Zenodo.

## What the project observed

All four programs had to return 7. The operator authorized the arithmetic variants after the reference and defect cases. Predictions preceded each arithmetic run.

| Source | Body | Computed value | Theorem | Verdict | Program exit |
|---|---|---:|---|---|---:|
| [A · Reference](fixtures/R023/app.rt) | `7` | 7 | Passed | Passed | 7 |
| [B · Defect](fixtures/R024/app.rt) | `8` | 8 | Return goal failed | Skipped | — |
| [C · Incorrect repair](fixtures/R025/app.rt) | `8 - 2` | 6 | Return goal failed | Skipped | — |
| [D · Correct repair](fixtures/R026/app.rt) | `8 - 1` | 7 | Passed | Passed | 7 |

The two accepted programs produced identical executable bytes. A separate comparison found that all 837 build outputs from compiler stages 4 and 5 agreed on one host. Neither comparison establishes compiler correctness. Four constant expressions cannot predict performance on unseen or AI-generated repairs.

## Check the package

Download the snapshot and run this command from its root with Python 3.9 or newer. It uses the standard library and works offline.

```sh
python3 check.py
```

The checker verifies the manifest, reconstructed inputs, reported decisions and timing calculations. It cannot run Rattle or authenticate the original diagnostics. The [audit](AUDIT.md) distinguishes the records reviewed locally from the material available here.

## Optional comparison for authorized reviewers

The restricted evidence archive is excluded from the public release. With authorized access, run the following command when the ZIP is in the parent directory.

```sh
python3 compare_evidence.py ../Rattle-Evidence-Private-v0.4.zip
```

The checker reads the archive as data. It compares build inventories, logic records, staged inputs, diagnostics, timing and exit records with the study. It also accepts the original v0.2 evidence ZIP by its exact digest. Keep that original private. No proof or executable runs.

## Attribution and review

[Anthropic’s Rattle and AnTT](https://github.com/anthropics/rattle/tree/3237c1496bb7566637d2bacf51c67d8c984d4e56) provide the compiler, proof checker, tactics and bootstrap design. This project documents local supervision, recovery, diagnostic classification and the fixed-contract experiment. The paper describes AI assistance.

For review, cite a record ID, state the claim you examined and identify the evidence that would change your assessment. Please omit private paths, run identifiers and machine details. This is an unreviewed technical report. Independent live replication remains pending.

### Upstream material

The single line in each `fixtures/R02*/proofs/Lib.antt` is extracted from the shell example in [bounds.sh](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/tests/prover/files/bounds.sh#L22-L34). The shell wrapper was omitted. The registration itself is unchanged and is also quoted in the paper. The application programs are staged variants of the minimal example in [swapped.sh](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/tests/prover/swapped.sh), with an explicit return condition and the four bodies shown above.

Copyright 2026 Anthropic PBC. The [upstream Apache 2.0 license](upstream/LICENSE.txt) and [upstream notice](upstream/NOTICE.txt) accompany those materials. The folder references in that notice refer to the upstream source tree. 

## Licensing

© 2026 Jason Ramsamooj. The original report, documentation and research data are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The author’s original software is available under [Apache 2.0](LICENSE). Upstream material retains its original terms. See [NOTICE](NOTICE) for scope and attribution.

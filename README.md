# APG-AMS: Supplementary Research Materials

**APG-AMS: Entropy-Guided Screening for Adaptive Metric Search in Distance-Based Learning**

Mohammad Amir Khusru Akhtar · Usha Martin University, Ranchi, India

This repository provides experimental source code, verified dataset partition information, machine-readable results, locked prediction records, statistical comparisons, and computational protocols supporting the accompanying article.

## Reproducible materials

| Directory or file | Contents |
| --- | --- |
| `Code/engine.py` | Distance-search and query-screening implementation |
| `Code/sensitivity.py` | Six-variant parameter-sensitivity evaluation |
| `Code/har_runtime.py` | Single-thread matched-budget HAR timing |
| `Code/pendigits_runtime.py` | Single-thread matched-budget Pendigits timing |
| `Code/requirements.txt` | Pinned Python package versions |
| `Code/A03B_evidence.tar.gz` | Recorded frozen data-partition evidence |
| `Datasets/` | Dataset identifiers, official URLs, acquisition script, and split hashes |
| `Protocol/` | Prespecified policies, budgets, seeds, preprocessing, analysis criteria |
| `Results/` | Independent accuracy, ablation, timing, and other recorded results |
| `Statistics/` | Statistical intervals, disagreement diagnostics, and analysis tables |
| `Theory/` | Mathematical derivations and verification code |
| `MANIFEST_SHA256.txt` | Byte-level SHA-256 integrity record |

Supplementary files are versioned in Git. Published numerical findings are specific to the described study conditions. The source datasets themselves are obtained from their official publishers.

## Complete supplementary evidence distribution

The corresponding distribution file is `APG_AMS_Publication_Supplement_Complete.zip`. The archive preserves the original twelve-dataset benchmark programs and recorded outputs alongside the independent HAR/Pendigits predictions, frozen partitions, sensitivity checkpoints and matched-budget timing records. Its `Supplement/SHA256SUMS.txt` lists the SHA-256 digest of every included scientific file. Once extracted, validate the archive from its parent directory with:

```bash
unzip -t APG_AMS_Publication_Supplement_Complete.zip
unzip -q APG_AMS_Publication_Supplement_Complete.zip -d extracted
cd extracted/Supplement
sha256sum -c SHA256SUMS.txt
```

The principal scripts and selected result tables are also provided as individually browsable repository files. Source datasets remain available from their official archives rather than being copied into the research distribution.

## Installation

Use Python 3.12. Install the pinned scientific packages:

```bash
python -m pip install -r Code/requirements.txt
```

Obtain official HAR and Pendigits dataset ZIP archives via `Datasets/DATA_PROVENANCE.md`. Preserve the original ZIP bytes: executable programs verify their SHA-256 checksums before running. Recover the frozen JSON partitions from `Code/A03B_evidence.tar.gz`; verify them against `Datasets/SPLIT_HASHES.csv` before evaluation. Training-only preprocessing and the fixed policy parameters are specified in `Protocol/PROTOCOL_FROZEN.md`.

## Independent sensitivity evaluation

```bash
cd Code
python sensitivity.py har /path/to/har.zip /path/to/har_split.json /path/to/output/har
python sensitivity.py pendigits /path/to/pendigits.zip /path/to/pendigits_split.json /path/to/output/pendigits
```

Each dataset produces `results.csv`, `predictions.npz`, `audit.json`, and resumable `cache/` entries. Results include 1,344 configurations for each dataset, across six one-factor variants, seven budgets, and fixed random seeds.

## Matched-budget elapsed-time measurements

```bash
python har_runtime.py /path/to/har.zip /path/to/har_split.json /path/to/timing/har full
python pendigits_runtime.py /path/to/pendigits.zip /path/to/pendigits_split.json /path/to/timing/pendigits full
```

The scripts use 2 warm-up and 10 measured repetitions per case, with uncached distance evaluation and single-thread numerical libraries. A `pilot` argument in place of `full` selects 32 test queries. Each run generates per-round JSON checkpoints, `timings.csv`, and an environment record. Runtime comparisons are conditional on the measured hardware and implementation.

## Interpretation

The original twelve-dataset benchmark, the independent held-out evaluation on HAR and Pendigits, and the parameter-sensitivity experiments serve different evidential purposes. The primary held-out comparison does **not** establish superiority of coordinate-entropy screening over confidence screening. At equal budgets, candidate-exponent counts are identical across policies; runtime differences must be assessed separately.

Data/code accessibility is not equivalent to a claim that a complete reproduction of every historical benchmark has been rerun. The supplementary manuscript details methodological limitations and statistical uncertainty. The SHA-256 manifest records the files currently deposited in this repository.

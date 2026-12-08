# Dataset provenance and official data sources

Datasets were obtained or specified using their UCI Machine Learning Repository descriptions. The underlying source datasets are not redistributed in this repository.

| Dataset | Official record | Features and applicable partition information |
| --- | --- | --- |
| Human Activity Recognition Using Smartphones (HAR) | https://doi.org/10.24432/C54S4K | 561 features; official test set of 2,947 queries; subject-disjoint official split |
| Pen-Based Recognition of Handwritten Digits (Pendigits) | https://doi.org/10.24432/C5MG6K | 16 features; official test set of 3,498 queries; test partition separated from training writers; individual writer IDs not distributed in the tabular files |
| Letter Recognition | https://doi.org/10.24432/C5ZP40 | 16 features; planned first 16,000 development observations and last 4,000 held-out observations; not included as a completed independent test evaluation |
| Mice Protein Expression | https://doi.org/10.24432/C50S3Z | 72 mice and 15 measurements per mouse; subject-level grouping is necessary for leakage-resistant evaluation |

The exact downloaded HAR and Pendigits source ZIP hashes, and their corresponding frozen partition hashes, are listed in `SPLIT_HASHES.csv`. A reader must verify those hashes before running `Code/sensitivity.py` or the matched-budget runtime programs.

Training-only median imputation and standardization prevent preprocessing leakage. Because Pendigits writer identifiers are not individually available in the provided tabular data, row-conditional inference is distinguished from writer-level independent inference. The HAR inference accounts for held-out subject clusters where identifiers are available. See `Protocol/PROTOCOL_FROZEN.md` and the article for further constraints.

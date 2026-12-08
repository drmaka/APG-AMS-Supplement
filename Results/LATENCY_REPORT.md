# Matched-budget runtime results

Elapsed times were measured using uncached Minkowski candidate-distance calculations and single-thread numerical libraries, with two warm-up repetitions excluded and ten subsequent measured rounds per condition. Timing observations are batch runtimes, not per-query online latencies.

## HAR, official test set (2,947 queries)

Hardware and software: Linux x86-64 Azure runner; Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, scikit-learn 1.8.0; one numerical thread.

| Policy | Budget | Median batch seconds |
| --- | ---: | ---: |
| Euclidean only | 0% | 4.767 |
| Five-exponent exhaustive search | 100% | 387.437 |
| High query entropy | 20% | 81.155 |
| Low Euclidean confidence | 20% | 81.282 |
| High query entropy | 40% | 158.187 |
| Low Euclidean confidence | 40% | 157.231 |

Median paired entropy/confidence runtime ratio: 0.9952 at 20%, 1.0016 at 40%. Candidate evaluations were 2,947 for Euclidean, 14,735 for exhaustive, 5,303 at 20%, and 7,663 at 40%. The three prespecified random-policy seeds had 20% median times 80.942, 81.198, 81.526 s, and 40% times 157.389, 157.507, 157.878 s.

## Pendigits, official test set (3,498 queries)

| Policy | Budget | Median batch seconds |
| --- | ---: | ---: |
| Euclidean only | 0% | 1.152 |
| Five-exponent exhaustive search | 100% | 14.530 |
| High query entropy | 20% | 3.922 |
| Low Euclidean confidence | 20% | 3.828 |
| High query entropy | 40% | 6.549 |
| Low Euclidean confidence | 40% | 6.542 |

Candidate evaluations were 3,498 for Euclidean, 17,490 for exhaustive, 6,298 at 20%, and 9,094 at 40%. The median paired entropy/confidence runtime ratios were approximately 1.0221 and 1.0090 at 20% and 40%, respectively.

## Scope and interpretation

At matched budgets, all screening policies select the same number of full-search queries and therefore have the same candidate-exponent count. Observed timing differences include ranking and screening overhead, rather than different exponent budgets. These measurements do not establish superiority of entropy screening. Results are batch- and implementation-specific; they do not establish production-scale indexing performance, universal scaling, per-query tail latency, or performance on unmeasured hardware. Original timing measurements are retained separately in the experimental evidence archive.

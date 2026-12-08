# Independent held-out classification accuracy

Classification accuracy (%) for the two independently evaluated public benchmark test sets. Random screening values are the means across 30 fixed random seeds. Policies are evaluated at matched fractions of queries receiving full five-exponent search.

| Dataset | Budget (%) | High entropy | Low confidence | Random mean | Hybrid |
| --- | ---: | ---: | ---: | ---: | ---: |
| Pendigits | 0 | 97.1698 | 97.1698 | 97.1698 | 97.1698 |
| Pendigits | 10 | 97.1698 | 97.2556 | 97.1746 | 97.1984 |
| Pendigits | 20 | 97.1698 | 97.2556 | 97.1879 | 97.1984 |
| Pendigits | 40 | 97.1412 | 97.2556 | 97.1974 | 97.1984 |
| Pendigits | 60 | 97.1984 | 97.2556 | 97.2175 | 97.1984 |
| Pendigits | 80 | 97.2842 | 97.2556 | 97.2298 | 97.1984 |
| Pendigits | 100 | 97.2556 | 97.2556 | 97.2556 | 97.2556 |
| HAR | 0 | 87.6145 | 87.6145 | 87.6145 | 87.6145 |
| HAR | 10 | 87.7163 | 88.6664 | 87.7650 | 88.6664 |
| HAR | 20 | 87.8521 | 89.0736 | 87.9120 | 89.0058 |
| HAR | 40 | 88.0556 | 89.0736 | 88.2083 | 89.0397 |
| HAR | 60 | 88.3950 | 89.0736 | 88.5284 | 89.0736 |
| HAR | 80 | 88.9040 | 89.0736 | 88.7886 | 89.0736 |
| HAR | 100 | 89.0736 | 89.0736 | 89.0736 | 89.0736 |

Machine-readable results: `A04_RECONCILED_ACCURACY.csv`; exploratory one-factor variations: `sensitivity/har/results.csv`, `sensitivity/pendigits/results.csv`. Each of the two latter tables contains 1,344 rows. The original held-out computations covered 269 screening configurations per dataset, including random-seed replications.

Coordinate entropy was not consistently preferable to confidence screening. See `Statistics/` and the article for the prespecified contrast estimates, bootstrap procedures, and uncertainty bounds.

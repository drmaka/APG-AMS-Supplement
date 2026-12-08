# Locked prediction disagreement diagnostics
Original title retained exactly: APG-AMS: Entropy-Guided Screening for Adaptive Metric Search in Distance-Based Learning.
Computed directly from recovered predictions.npz, scores.npz and masks.npz for 3498 Pendigits and 2947 HAR queries. Target D=(L2 != FullP), not correctness improvement. No reranking or new distances. sklearn average_precision_score and roc_auc_score applied to D and locked policy scores.
|dataset|policy|AP|AUROC|captured D at 20%|captured D at 40%|
|---|---|---:|---:|---:|---:|
|HAR|high_entropy|.034312|.472366|21|40|
|HAR|low_confidence|.246585|.940473|102|103|
|HAR|vote_entropy|.230106|.926539|101|103|
|HAR|boundary_margin|.051410|.570351|36|48|
|HAR|pairwise_sensitivity|.050795|.587891|31|53|
|HAR|hybrid|.309279|.942089|101|102|
|HAR|confidence_model|.329403|.944537|101|102|
|Pendigits|high_entropy|.002969|.489679|0|4|
|Pendigits|low_confidence|.317495|.989306|10|10|
|Pendigits|vote_entropy|.291889|.986325|10|10|
|Pendigits|boundary_margin|.012728|.705447|4|7|
|Pendigits|pairwise_sensitivity|.011646|.667087|4|7|
|Pendigits|hybrid|.002453|.102867|1|1|
|Pendigits|confidence_model|.002184|.100917|1|1|
Total D: HAR 103, Pendigits 10. Low entropy captures 25/46 HAR and 1/4 Pendigits at 20/40. HAR descending entropy quintile sizes 590,590,589,589,589 with D counts 21,19,17,21,25; confidence counts 102,1,0,0,0. Pendigits quintile sizes 700,700,700,699,699 with entropy counts 0,4,2,3,1; confidence 10,0,0,0,0. Ties broken by locked IDs. These descriptive results show confidence concentrates prediction changes, not necessarily improvements. No causal or population equivalence claim. Correctness-target AP requires labels absent from current local archives. Full Pendigits timing and k/grid/transform sensitivity require source features, labels and frozen splits not present locally. 

# Locked prediction verification and reported evaluation statistics
Original title: APG-AMS: Entropy-Guided Screening for Adaptive Metric Search in Distance-Based Learning.
HAR archive SHA256 bce7b2ffecf5d57c6316bc9394987bd9a9e0b0e1c834722f1835db9ad0b34bf5; Pendigits uploaded archive SHA256 88a68126324fb4a84e08f49c91c872a95eb7956cedf21bcd298802a40733b385. Extracted locally; all four files in each LOCK.sha256 verified. Recovered accuracy.csv has 269 rows per dataset, 538 total. Weighted F1 recovered, not recomputed (labels not independently retrieved).
|policy|Pendigits weighted F1 %|HAR weighted F1 %|
|---|---:|---:|
|L2|97.1710|87.4919|
|FullP|97.2550|88.9560|
|entropy20|97.1710|87.7307|
|confidence20|97.2550|88.9545|
|hybrid20|97.1997|88.8874|
|entropy40|97.1414|87.9222|
|confidence40|97.2550|88.9560|
|hybrid40|97.1997|88.9200|
## Direct locked prediction comparison: hybrid vs confidence-only model
Budget order 0,10,20,40,60,80,100.
HAR differing predictions: 0,7,0,0,0,0,0; differing mask entries: 0,22,62,206,204,152,0.
Pendigits differing predictions: 0,0,0,0,0,0,0; differing mask entries: 0,250,612,1060,1098,770,0.
At both primary budgets the prediction vectors are identical on both datasets, despite different routing. Therefore every prediction-based accuracy difference is exactly zero on these fixed test sets; paired bootstrap differences also identically zero. This is not population equivalence. No new distance computation. These summaries refer to locked recorded outputs; they are not a separate repetition of the full computational experiment. Full timing and parameter sensitivity are reported in separate records.

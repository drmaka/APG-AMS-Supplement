# Pendigits full runtime and cross-dataset consolidation
Source: committed timings.csv, 144 rows, 24 warmups excluded, 120 measured rows. Median seconds by case; candidate counts per batch.

FullP/100/31001, 10, 14.530271531499999, 17490
L2/0/31001, 10, 1.1524968174999999, 3498
high_entropy/20/31001, 10, 3.9217806150000003, 6298
high_entropy/40/31001, 10, 6.548645315, 9094
low_confidence/20/31001, 10, 3.8284094709999996, 6298
low_confidence/40/31001, 10, 6.5416644595, 9094
random/20/31001, 10, 3.841247398, 6298
random/20/31002, 10, 3.8278026484999996, 6298
random/20/31003, 10, 3.8256398684999997, 6298
random/40/31001, 10, 6.5514154575, 9094
random/40/31002, 10, 6.4640953275, 9094
random/40/31003, 10, 6.506677945, 9094

Paired median entropy/confidence ratios and percentile 95% bootstrap intervals (10000 draws, deterministic JS LCG seed 41001; not NumPy RNG):
20, 1.0221357598282872, 1.0116228649069212, 1.0365502463700103
40, 1.0090154118232837, 0.9966339426661034, 1.0173113932274445
HAR paired ratios from ADDITIONAL_SUMMARIES.md: 20% 0.995174 [0.988787,1.003797]; 40% 1.001574 [1.000170,1.007486]. HAR entropy minus confidence accuracy pp -1.221581/-1.017984; Pendigits -0.085763/-0.114351. Timing uncertainty conditional on runner, not cross-machine inference. No sensitivity computation claimed.

# Additional descriptive analysis
Accuracy-budget trapezoidal AUC, normalized budget 0–1, derived from rounded A04 committed accuracy table (not raw predictions):

```csv
dataset,policy,accuracy_budget_auc_percent
Pendigits,entropy,97.201260
Pendigits,confidence,97.251310
Pendigits,random,97.208635
Pendigits,hybrid,97.202690
HAR,entropy,88.308450
HAR,confidence,88.959925
HAR,random,88.356445
HAR,hybrid,88.942975
```
HAR actual downloaded full timing artifact SHA256 f7e84a2bacf8026cad2d355e9c225e0846f688bea4b40173467a4586e30b91f6. New paired round bootstrap (10,000 draws, NumPy default_rng seed 41001, sequential budgets, resample 10 measured paired rounds, median ratio): 20% 0.995174, percentile 95% interval [0.988787,1.003797]; 40% 1.001574 [1.000170,1.007486]. Descriptive conditional timing uncertainty, not cross-machine inference. No new accuracy bootstrap or component ablation claimed. EERO primary proceedings metadata rechecked: Valade, Hebiri, Gay (2025), PMLR 286:4290–4308, https://proceedings.mlr.press/v286/valade25a.html; related budgeted neural early exit, not direct evidence for metric routing. Original title retained.

# k-anonymity: every combination of quasi-identifiers
# must appear at least k times.
import pandas as pd

df = pd.DataFrame({
    "zip3":      ["891", "891", "891", "890", "890", "890"],
    "age_band":  ["30-39", "30-39", "30-39", "40-49", "40-49", "50-59"],
    "diagnosis": ["A", "B", "A", "C", "A", "B"],   # sensitive
})
groups = df.groupby(["zip3", "age_band"]).size()
print(groups)
print("k =", groups.min())   # k = 1: one person can be singled out

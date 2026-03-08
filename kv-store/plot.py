import pandas as pd
import matplotlib.pyplot as plt

# paths
array_csv = "cache.csv"
original_csv = "kv-store-source/kv-store/cache_original_STR.csv"

def load_ratios(path):
    data = pd.read_csv(path, header=None)
    data.columns = ["miss", "access"]

    # keep only sensible rows
    data = data[data["access"] > 0].copy()
    data["ratio"] = data["miss"] / data["access"]
    data = data[(data["ratio"] >= 0) & (data["ratio"] <= 1)].copy()

    return data["ratio"]

array_ratio = load_ratios(array_csv)
original_ratio = load_ratios(original_csv)

print("Array buckets:")
print(array_ratio.describe())
print()
print("Original linked list:")
print(original_ratio.describe())

plt.figure(figsize=(10, 6))

# one combined histogram
plt.hist(
    original_ratio,
    bins=40,
    range=(0, 0.15),
    alpha=0.6,
    label="Original linked list"
)

plt.hist(
    array_ratio,
    bins=40,
    range=(0, 0.15),
    alpha=0.6,
    label="Array buckets"
)

plt.xlabel("L1 miss ratio")
plt.ylabel("Frequency")
plt.title("STR hash: original vs array buckets")
plt.legend()
plt.tight_layout()

plt.savefig("hist_compare_STR.pdf", dpi=150, bbox_inches="tight")
plt.show()

print("Saved: hist_compare_STR.pdf")
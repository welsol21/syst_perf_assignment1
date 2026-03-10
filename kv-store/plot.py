import pandas as pd
import matplotlib.pyplot as plt

pairs = {
    "STR": (
        "kv-store-source/kv-store/cache_original_STR.csv",
        "cache_STR.csv",
    ),
    "DJB2": (
        "kv-store-source/kv-store/cache_original_DJB2.csv",
        "cache_DJB2.csv",
    ),
    "MURMUR": (
        "kv-store-source/kv-store/cache_original_MURMUR.csv",
        "cache_MURMUR.csv",
    ),
}

def load_ratios(path):
    data = pd.read_csv(path, header=None)
    data.columns = ["miss", "access"]

    # keep only sensible rows
    data = data[data["access"] > 0].copy()
    data["ratio"] = data["miss"] / data["access"]
    data = data[(data["ratio"] >= 0) & (data["ratio"] <= 1)].copy()

    return data["ratio"]

fig, axes = plt.subplots(1, 3, figsize=(16, 5), sharey=True)

for ax, (name, (original_csv, array_csv)) in zip(axes, pairs.items()):
    original_ratio = load_ratios(original_csv)
    array_ratio = load_ratios(array_csv)

    print(f"\n{name} — Original linked list:")
    print(original_ratio.describe())
    print()
    print(f"{name} — Array buckets:")
    print(array_ratio.describe())

    ax.hist(
        original_ratio,
        bins=40,
        range=(0, 0.15),
        alpha=0.6,
        label="Original linked list"
    )

    ax.hist(
        array_ratio,
        bins=40,
        range=(0, 0.15),
        alpha=0.6,
        label="Array buckets"
    )

    ax.set_title(name)
    ax.set_xlabel("L1 miss ratio")
    ax.grid(axis="y", alpha=0.2)

axes[0].set_ylabel("Frequency")
axes[1].legend()

plt.suptitle("Original linked list vs array buckets by hash function")
plt.tight_layout()

plt.savefig("hist_overlay_3hash1.pdf", dpi=150, bbox_inches="tight")
plt.savefig("hist_overlay_3hash1.png", dpi=150, bbox_inches="tight")
plt.show()

print("\nSaved: hist_overlay_3hash.pdf")
print("Saved: hist_overlay_3hash.png")
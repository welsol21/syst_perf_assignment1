import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("cache.csv", header=None)
data.columns = ["miss", "access"]

data = data[data["access"] > 0].copy()
data["ratio"] = data["miss"] / data["access"]

print(data["ratio"].describe())

plt.figure()
data["ratio"].hist(bins=40)
plt.xlabel("L1 miss ratio")
plt.ylabel("Frequency")
plt.title("Hash=STR")
plt.savefig("hist_STR.pdf", dpi=150, bbox_inches="tight")
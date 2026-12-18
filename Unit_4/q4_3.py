# Name: Jaya Ghosh
# Roll No: 10614
# Unit: 4
# Question: 4.3
# NumPy Numerical Weather/Sales Matrix Analyzer

import numpy as np

np.random.seed(42)

# 1D array of 120 random values -> (30, 4) matrix
flat = np.random.randint(100, 1000, size=120).astype(float)
data = flat.reshape(30, 4)          # 30 days x 4 stores

# Insert some invalid values (negative) to clean later
data[3, 1] = -1
data[10, 2] = -1
data[20, 0] = -1

stores = ["Store A", "Store B", "Store C", "Store D"]
print("Shape of matrix:", data.shape)
print("First 5 days:\n", data[:5])

# Weekly view (3, 10, 4)
weekly = data.reshape(3, 10, 4)
print("\nWeekly view shape:", weekly.shape)

# ---- Replace invalid values with masked medians ----
mask = data < 0
valid = np.ma.masked_array(data, mask=mask)
medians = np.ma.median(valid, axis=0)
clean = np.where(mask, medians, data)
print("\nInvalid values found:", int(mask.sum()))
print("Column medians used:", np.round(medians.filled(), 2))

weekly = clean.reshape(3, 10, 4)

# ---- Row-wise / column-wise statistics ----
print("\n--- Column-wise (per store) ---")
print("Sum   :", clean.sum(axis=0))
print("Mean  :", np.round(clean.mean(axis=0), 2))
print("Std   :", np.round(clean.std(axis=0), 2))
print("Argmax (best day index):", clean.argmax(axis=0))

print("\n--- Row-wise (per day), first 5 days ---")
print("Sum   :", clean.sum(axis=1)[:5])
print("Mean  :", np.round(clean.mean(axis=1)[:5], 2))
print("Argmax (best store index):", clean.argmax(axis=1)[:5])

# ---- Slicing ----
print("\nWeek 2, all stores (first 3 days):\n", weekly[1, :3, :])
print("Store C (index 2), week 3:", weekly[2, :, 2])
print("Day 5 to 9, Store A and B:\n", clean[5:10, 0:2])

# ---- Boolean indexing: outliers above 90th percentile ----
p90 = np.percentile(clean, 90)
outliers = clean[clean > p90]
print("\n90th percentile:", round(p90, 2))
print("Outliers above 90th percentile:", outliers)

# ---- Broadcasting ----
store_totals = clean.sum(axis=0)
share_pct = clean / store_totals * 100          # (30,4) / (4,) broadcast
print("\nPercentage share of day 1 in each store's total:", np.round(share_pct[0], 2))

tax_rates = np.array([5, 12, 18, 5]) / 100      # per-store tax
with_tax = clean * (1 + tax_rates)              # broadcast across rows
print("First day after store-wise tax:", np.round(with_tax[0], 2))

normalized = (clean - clean.mean(axis=0)) / clean.std(axis=0)
print("First day normalized (z-score):", np.round(normalized[0], 2))
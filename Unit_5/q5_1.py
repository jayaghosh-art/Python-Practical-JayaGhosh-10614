# Name: Jaya Ghosh
# Roll No: 10614
# Unit: 5
# Question: 5.1
# End-to-End Sales Data Cleaning & Aggregation

import numpy as np
import pandas as pd

rows = [
    (1001, "2026-01-05", "North", "Electronics", "Laptop", 3, 55000),
    (1002, "2026-01-07", "South", "Electronics", "Phone", 5, 20000),
    (1003, "2026-01-10", "East", "Furniture", "Chair", 10, 3500),
    (1004, "2026-01-12", "West", "Furniture", "Desk", 4, 8000),
    (1005, "2026-01-15", "North", "Stationery", "Notebook", 50, 60),
    (1006, "2026-01-18", "South", "Stationery", "Pen", 200, 10),
    (1007, "2026-01-20", None, "Electronics", "Tablet", 6, 25000),
    (1008, "2026-01-22", "East", "Electronics", "Monitor", np.nan, 12000),
    (1009, "2026-01-25", "West", "Furniture", "Shelf", 7, np.nan),
    (1010, "2026-01-28", "North", None, "Mouse", 30, 500),
    (1011, "2026-02-02", "South", "Electronics", "Keyboard", 15, 1200),
    (1012, "2026-02-05", "East", "Stationery", "Stapler", 40, 150),
    (1013, "2026-02-08", "West", "Furniture", "Sofa", 2, 30000),
    (1014, "2026-02-10", "North", "Electronics", "Printer", 4, 9000),
    (1015, "2026-02-14", "South", "Stationery", "Marker", 100, 25),
    (1003, "2026-01-10", "East", "Furniture", "Chair", 10, 3500),     # duplicate
    (1006, "2026-01-18", "South", "Stationery", "Pen", 200, 10),      # duplicate
]
df = pd.DataFrame(rows, columns=["Order_ID", "Date", "Region", "Category",
                                 "Product", "Units_Sold", "Unit_Price"])

print("===== RAW DATA =====")
print(df)
print("\nMissing values per column:\n", df.isnull().sum())
print("Duplicate rows:", df.duplicated().sum())

# ---- Cleaning ----
df = df.drop_duplicates().reset_index(drop=True)
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
df["Category"] = df["Category"].fillna(df["Category"].mode()[0])
df["Date"] = pd.to_datetime(df["Date"])

# ---- Series arithmetic (aligned on index) ----
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

print("\n===== CLEANED DATA =====")
print(df)

# ---- loc / iloc ----
print("\nFirst 3 rows, selected columns (iloc):")
print(df.iloc[:3, [0, 4, 7]])
print("\nOrders from North region (loc):")
print(df.loc[df["Region"] == "North", ["Order_ID", "Product", "Total_Sales"]])
print("\nOrders with Total_Sales > 50000 (loc):")
print(df.loc[df["Total_Sales"] > 50000, ["Order_ID", "Product", "Total_Sales"]])

# ---- Grouped summaries ----
print("\n===== SALES BY REGION =====")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))

print("\n===== SALES BY CATEGORY =====")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))

print("\n===== DESCRIBE =====")
print(df.describe())
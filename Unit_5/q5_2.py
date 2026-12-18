# Name: Jaya Ghosh
# Roll No: 10614
# Unit: 5
# Question: 5.2
# Multi-Chart Student Performance Report

import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")   # save charts without opening windows
import matplotlib.pyplot as plt

BASE = os.path.dirname(os.path.abspath(__file__))

np.random.seed(7)
subjects = ["Maths", "Physics", "Chemistry", "English", "Computer"]
n = 25

df = pd.DataFrame(
    np.random.randint(30, 100, size=(n, 5)),
    columns=subjects,
)
df.insert(0, "Student", [f"Student_{i + 1}" for i in range(n)])

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / 5


def grade(p):
    if p >= 80:
        return "A"
    elif p >= 65:
        return "B"
    elif p >= 50:
        return "C"
    elif p >= 40:
        return "D"
    return "F"


df["Grade"] = df["Percentage"].apply(grade)

print(df)
averages = df[subjects].mean()
print("\nSubject averages:\n", averages.round(2))
grade_counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"]).dropna()
print("\nGrade distribution:\n", grade_counts)

# ---- (a) Bar chart ----
plt.figure(figsize=(8, 5))
colors = ["#4C72B0", "#55A868", "#C44E52", "#8172B2", "#CCB974"]
bars = plt.bar(subjects, averages.values, color=colors, label="Average marks")
for bar in bars:
    plt.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.5,
             f"{bar.get_height():.1f}", ha="center", fontsize=10)
plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.ylim(0, 100)
plt.grid(axis="y", linestyle="--", alpha=0.6)
plt.legend()
plt.tight_layout()
plt.savefig(os.path.join(BASE, "bar_chart.png"), dpi=300)
plt.close()

# ---- (b) Pie chart ----
plt.figure(figsize=(7, 7))
explode = [0.1 if v == grade_counts.max() else 0 for v in grade_counts.values]
plt.pie(grade_counts.values, labels=grade_counts.index, explode=explode,
        autopct="%1.1f%%", shadow=True, startangle=90)
plt.title("Grade Distribution")
plt.legend(title="Grades", loc="best")
plt.tight_layout()
plt.savefig(os.path.join(BASE, "pie_chart.png"), dpi=300)
plt.close()

# ---- (c) Histogram ----
plt.figure(figsize=(8, 5))
plt.hist(df["Percentage"], bins=8, color="#4C72B0", edgecolor="black",
         label="Students")
plt.title("Distribution of Overall Percentages")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.grid(axis="y", linestyle="--", alpha=0.6)
plt.legend()
plt.tight_layout()
plt.savefig(os.path.join(BASE, "histogram.png"), dpi=300)
plt.close()

print("\nCharts saved: bar_chart.png, pie_chart.png, histogram.png")
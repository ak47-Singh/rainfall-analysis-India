import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid", palette="pastel")

# Dataset
df = pd.read_csv(r"C:\Users\ASUS\OneDrive\Desktop\python project CA2\rainfall.csv")
# Data Cleaned
if "SUBDIVISION" in df.columns:
    df.rename(columns={"SUBDIVISION": "STATE"}, inplace=True)

df = df.fillna(0)
df.columns = df.columns.str.upper()

# Removing unwanted region
unwanted = ["ANDAMAN & NICOBAR ISLANDS", "LAKSHADWEEP"]
df = df[~df["STATE"].isin(unwanted)]

# CM column (1 cm = 10 mm)
df["ANNUAL_CM"] = df["ANNUAL"] / 10

# Analysis
state_rain = df.groupby("STATE")["ANNUAL"].mean().sort_values(ascending=False)
top10 = state_rain.head(10)

latest_year = df["YEAR"].max()

#  Bar Graph
plt.figure(figsize=(10,5))
colors = sns.color_palette("viridis", len(top10))
top10.plot(kind='bar', color=colors)

plt.title("Top 10 Rainfall Regions in India (mm)", fontsize=14)
plt.ylabel("Rainfall (mm)", fontsize=12)
plt.xlabel("State/Region")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Line Chart (Punjab)
state_name = "PUNJAB"
state_data = df[df["STATE"] == state_name]

plt.figure(figsize=(10,5))
plt.plot(state_data["YEAR"], state_data["ANNUAL"], color="#2ca02c", linewidth=2)

plt.title(f"Rainfall Trend in {state_name} (mm)", fontsize=14)
plt.xlabel("Year")
plt.ylabel("Rainfall (mm)")
plt.grid(alpha=0.3)
plt.show()

# Pie Chart 
top5 = state_rain.head(5)

plt.figure(figsize=(6,6))
colors = sns.color_palette("Set2", len(top5))

plt.pie(top5, labels=top5.index, autopct='%1.1f%%', colors=colors, startangle=140)
plt.title("Top 5 Rainfall Contribution", fontsize=13)
plt.show()

# Heatmap
monthly = df.groupby("STATE").mean(numeric_only=True)

months = ["JAN","FEB","MAR","APR","MAY","JUN","JUL","AUG","SEP","OCT","NOV","DEC"]
months = [m for m in months if m in monthly.columns]

monthly = monthly[months]

plt.figure(figsize=(12,8))
sns.heatmap(monthly, cmap="YlGnBu", linewidths=0.3)

plt.title("Average Monthly Rainfall Heatmap (mm)", fontsize=14)
plt.show()

# Histogram 
plt.figure(figsize=(8,5))
sns.histplot(df["ANNUAL"], bins=30, kde=True, color="#ff7f0e")

plt.title("Distribution of Annual Rainfall (mm)", fontsize=13)
plt.xlabel("Rainfall (mm)")
plt.ylabel("Frequency")
plt.show()


# Boxplot 
plt.figure(figsize=(8,5))
sns.boxplot(x=df["ANNUAL"], color="#9467bd")

plt.title("Rainfall Outliers Detection (mm)", fontsize=13)
plt.xlabel("Rainfall (mm)")
plt.show()

print("\n✅ LinkedIn-Ready Graphs Generated Successfully!")
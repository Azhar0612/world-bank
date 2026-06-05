# Task 01: Data Visualization (Final Clean Version)
# Name: Ajju

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import matplotlib

# Fix font warnings
matplotlib.rcParams['font.family'] = 'DejaVu Sans'

# Style
plt.style.use('dark_background')
sns.set_style("darkgrid")

# ---------------- LOAD DATA ----------------
df = pd.read_csv("data/population.csv", skiprows=4)

# ---------------- CLEAN DATA ----------------
df = df[['Country Name', '2022']]
df = df.dropna()

# Convert to millions
df['Population (Millions)'] = df['2022'] / 1e6

# Top 10 countries
top10 = df.sort_values(by='Population (Millions)', ascending=False).head(10)

# ---------------- BAR CHART ----------------
plt.figure(figsize=(12, 6))

sns.barplot(
    x='Country Name',
    y='Population (Millions)',
    data=top10
)

plt.xticks(rotation=45, ha='right')
plt.title("Top 10 Countries by Population (2022)", fontsize=16, weight='bold')
plt.xlabel("Country")
plt.ylabel("Population (Millions)")

plt.tight_layout()
plt.savefig("output/bar_chart.png", dpi=300)

# Show first graph
plt.show()
plt.close()

# ---------------- HISTOGRAM ----------------
plt.figure(figsize=(10, 5))

sns.histplot(df['Population (Millions)'], bins=30)

plt.title("Population Distribution (2022)", fontsize=16, weight='bold')
plt.xlabel("Population (Millions)")
plt.ylabel("Number of Countries")

plt.tight_layout()
plt.savefig("output/histogram.png", dpi=300)

# Show second graph
plt.show()
plt.close()

# ---------------- DONE ----------------
print("🔥 Both charts displayed and saved successfully!")
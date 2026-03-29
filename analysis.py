# ============================================================
# PROJECT: Inflation Dynamics & Consumption Behavior — India
# AUTHOR: Aviral (for CV / NITI Aayog)
# ============================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# ------------------------------------------------------------
# 0. STYLE (clean, minimal)
# ------------------------------------------------------------
plt.rcParams.update({
    'figure.dpi': 150,
    'axes.spines.top': False,
    'axes.spines.right': False
})

# ------------------------------------------------------------
# 1. LOAD DATA
# ------------------------------------------------------------
df_raw = pd.read_excel("data.xlsx")

print("\n=== RAW DATA ===")
print(df_raw.head())

# ------------------------------------------------------------
# 2. CLEAN DATA
# ------------------------------------------------------------
df_raw.columns = df_raw.columns.str.strip().str.lower().str.replace(' ', '_')

# Expected columns: year, month, group, index
df = df_raw.rename(columns={'index': 'cpi_index'})

# Drop bad rows
df = df.dropna(subset=['year', 'month', 'group', 'cpi_index'])

# Standardize
df['group'] = df['group'].astype(str).str.strip().str.title()

# ------------------------------------------------------------
# 3. DATE CREATION
# ------------------------------------------------------------
month_map = {
    'January':1,'February':2,'March':3,'April':4,'May':5,'June':6,
    'July':7,'August':8,'September':9,'October':10,'November':11,'December':12
}

if df['month'].dtype == object:
    df['month_num'] = df['month'].map(month_map)
else:
    df['month_num'] = df['month']

df['date'] = pd.to_datetime(dict(year=df['year'], month=df['month_num'], day=1))
df = df.sort_values(['group', 'date'])

# ------------------------------------------------------------
# 4. CALCULATE INFLATION (IMPORTANT)
# ------------------------------------------------------------
# YoY Inflation = (Index_t / Index_t-12 - 1) * 100

df['inflation'] = (
    df.groupby('group')['cpi_index']
      .pct_change(12) * 100
)

# Drop initial NaNs from calculation
df = df.dropna(subset=['inflation'])

print("\n=== DATA AFTER CLEANING ===")
print(df.head())

# ------------------------------------------------------------
# 5. CATEGORY CLASSIFICATION
# ------------------------------------------------------------
def classify(group):
    g = group.lower()
    if 'food' in g or 'vegetable' in g or 'milk' in g or 'cereal' in g:
        return 'Food'
    elif 'fuel' in g:
        return 'Fuel'
    else:
        return 'Core'

df['category'] = df['group'].apply(classify)

# ------------------------------------------------------------
# 6. AGGREGATION
# ------------------------------------------------------------
# Category-wise monthly inflation
cat_monthly = (
    df.groupby(['date', 'category'])['inflation']
      .mean()
      .reset_index()
)

# Headline inflation
if 'General' in df['group'].values:
    headline = df[df['group'] == 'General'][['date', 'inflation']]
    headline = headline.rename(columns={'inflation': 'headline'})
else:
    headline = df.groupby('date')['inflation'].mean().reset_index()
    headline.rename(columns={'inflation': 'headline'}, inplace=True)

# Pivot for analysis
pivot_cat = cat_monthly.pivot(index='date', columns='category', values='inflation')

# ------------------------------------------------------------
# 7. VISUALIZATIONS
# ------------------------------------------------------------

# --- 1. Headline Inflation ---
plt.figure(figsize=(10,5))
plt.plot(headline['date'], headline['headline'])
plt.axhline(4, linestyle='--')
plt.axhline(6, linestyle=':')
plt.title("Headline CPI Inflation (YoY)")
plt.ylabel("Inflation (%)")
plt.grid()
plt.savefig("01_headline.png")
plt.show()

# --- 2. Category Inflation ---
pivot_cat.plot(figsize=(10,5))
plt.title("Food vs Fuel vs Core Inflation")
plt.ylabel("Inflation (%)")
plt.grid()
plt.savefig("02_category.png")
plt.show()

# --- 3. Average Inflation by Group ---
avg_group = df.groupby('group')['inflation'].mean().sort_values()

avg_group.plot(kind='barh', figsize=(8,10))
plt.title("Average Inflation by CPI Component")
plt.savefig("03_group_avg.png")
plt.show()

# --- 4. Heatmap ---
heat = headline.copy()
heat['year'] = heat['date'].dt.year
heat['month'] = heat['date'].dt.strftime('%b')

pivot_heat = heat.pivot_table(index='month', columns='year', values='headline')

sns.heatmap(pivot_heat, annot=True, fmt=".1f")
plt.title("Inflation Heatmap")
plt.savefig("04_heatmap.png")
plt.show()

# --- 5. Correlation ---
corr = pivot_cat.corr()

sns.heatmap(corr, annot=True)
plt.title("Correlation Between Categories")
plt.savefig("05_correlation.png")
plt.show()

# --- 6. Volatility ---
plt.figure(figsize=(10,5))
for col in pivot_cat.columns:
    plt.plot(pivot_cat[col].rolling(6).std(), label=col)

plt.legend()
plt.title("Rolling Volatility (6 months)")
plt.savefig("06_volatility.png")
plt.show()

# ------------------------------------------------------------
# 8. OUTPUTS FOR ANALYSIS (SEND ME THIS)
# ------------------------------------------------------------

print("\n=== CATEGORY STATS ===")
print(cat_monthly.groupby('category')['inflation'].describe())

print("\n=== CORRELATION ===")
print(corr)

print("\n=== TOP 10 INFLATION MONTHS ===")
print(headline.sort_values(by='headline', ascending=False).head(10))

print("\n=== VOLATILITY (STD DEV) ===")
print(pivot_cat.std())

print("\n✅ DONE")
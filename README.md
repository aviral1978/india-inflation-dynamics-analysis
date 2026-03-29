# Inflation Dynamics and Consumption Behavior Analysis in India

## Objective
To analyze CPI inflation trends in India by decomposing it into Food, Fuel, and Core components and deriving policy-relevant insights.

## Data
- Source: CPI Data (Base Year 2012)
- Frequency: Monthly
- Variables: Year, Month, Category, CPI Index

## Methodology
- Cleaned raw CPI data using Pandas
- Computed Year-on-Year (YoY) inflation from CPI index
- Categorized components into Food, Fuel, and Core
- Conducted:
  - Time-series analysis
  - Category-wise comparison
  - Correlation analysis
  - Volatility analysis

## Key Findings

1. **Persistent Inflation**
   - CPI remains mostly between 5–7%, above RBI target

2. **Food Inflation Dominates**
   - Highest average and high volatility (supply-driven)

3. **Fuel Inflation is External**
   - Driven by global oil shocks and pricing policy

4. **Core Inflation is Sticky**
   - Stable but consistently elevated (~5–6%)

5. **Multi-Dimensional Inflation**
   - Weak correlation between food and fuel
   - Fuel influences core inflation

## Policy Implications

- Strengthen agricultural supply chains
- Reduce dependence on imported fuel
- Use targeted inflation control policies
- Protect low-income households from food inflation

## Tools Used
Python (Pandas, NumPy, Matplotlib, Seaborn)
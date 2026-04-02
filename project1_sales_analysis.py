# ============================================================
# Project: UK Retail Sales Analysis
# Author:  [Your Name]
# Description: Analyses 6 months of UK retail sales data to
#              identify trends, top regions, and best-selling
#              product categories.
# Tools: Python, pandas, matplotlib
# ============================================================

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import os

# ----------------------------------------------------------
# 1. LOAD DATA
# ----------------------------------------------------------
df = pd.read_csv("project1_sales_data.csv")

# Convert the Date column to a proper datetime type
df["Date"] = pd.to_datetime(df["Date"])

# Add a Month column (e.g. "Jan 2024") for grouping
df["Month"] = df["Date"].dt.to_period("M").astype(str)

print("=== Data Preview ===")
print(df.head())
print(f"\nTotal rows: {len(df)}")
print(f"Date range: {df['Date'].min().date()} to {df['Date'].max().date()}")

# ----------------------------------------------------------
# 2. SUMMARY STATISTICS
# ----------------------------------------------------------
print("\n=== Summary Statistics ===")
total_revenue = df["Total_Revenue_GBP"].sum()
total_units   = df["Units_Sold"].sum()
print(f"Total Revenue:  £{total_revenue:,.2f}")
print(f"Total Units Sold: {total_units:,}")
print(f"Average Order Revenue: £{df['Total_Revenue_GBP'].mean():,.2f}")

# ----------------------------------------------------------
# 3. REVENUE BY REGION
# ----------------------------------------------------------
revenue_by_region = (
    df.groupby("Region")["Total_Revenue_GBP"]
    .sum()
    .sort_values(ascending=False)
)

print("\n=== Revenue by Region ===")
print(revenue_by_region.apply(lambda x: f"£{x:,.2f}"))

# ----------------------------------------------------------
# 4. REVENUE BY PRODUCT CATEGORY
# ----------------------------------------------------------
revenue_by_category = (
    df.groupby("Product_Category")["Total_Revenue_GBP"]
    .sum()
    .sort_values(ascending=False)
)

print("\n=== Revenue by Product Category ===")
print(revenue_by_category.apply(lambda x: f"£{x:,.2f}"))

# ----------------------------------------------------------
# 5. MONTHLY REVENUE TREND
# ----------------------------------------------------------
monthly_revenue = (
    df.groupby("Month")["Total_Revenue_GBP"]
    .sum()
    .reset_index()
)

print("\n=== Monthly Revenue ===")
print(monthly_revenue.to_string(index=False))

# ----------------------------------------------------------
# 6. TOP SALES REPRESENTATIVE
# ----------------------------------------------------------
rep_revenue = (
    df.groupby("Sales_Rep")["Total_Revenue_GBP"]
    .sum()
    .sort_values(ascending=False)
)

print("\n=== Revenue by Sales Rep ===")
print(rep_revenue.apply(lambda x: f"£{x:,.2f}"))

# ----------------------------------------------------------
# 7. VISUALISATIONS
# ----------------------------------------------------------
os.makedirs("charts", exist_ok=True)

# --- Chart 1: Revenue by Region (Bar Chart) ---
fig, ax = plt.subplots(figsize=(8, 5))
ax.bar(revenue_by_region.index, revenue_by_region.values,
       color=["#003f5c", "#2f4b7c", "#665191", "#a05195", "#d45087"])
ax.set_title("Total Revenue by Region (Jan–Jun 2024)", fontsize=14, fontweight="bold")
ax.set_xlabel("Region")
ax.set_ylabel("Revenue (£)")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"£{x:,.0f}"))
ax.tick_params(axis="x", rotation=15)
plt.tight_layout()
plt.savefig("charts/revenue_by_region.png", dpi=150)
plt.close()
print("\n✅ Saved: charts/revenue_by_region.png")

# --- Chart 2: Revenue by Product Category (Pie Chart) ---
fig, ax = plt.subplots(figsize=(7, 7))
ax.pie(
    revenue_by_category.values,
    labels=revenue_by_category.index,
    autopct="%1.1f%%",
    startangle=140,
    colors=["#003f5c", "#2f4b7c", "#665191", "#a05195", "#d45087"]
)
ax.set_title("Revenue Share by Product Category", fontsize=14, fontweight="bold")
plt.tight_layout()
plt.savefig("charts/revenue_by_category.png", dpi=150)
plt.close()
print("✅ Saved: charts/revenue_by_category.png")

# --- Chart 3: Monthly Revenue Trend (Line Chart) ---
fig, ax = plt.subplots(figsize=(9, 5))
ax.plot(monthly_revenue["Month"], monthly_revenue["Total_Revenue_GBP"],
        marker="o", linewidth=2.5, color="#003f5c", markersize=8)
ax.fill_between(monthly_revenue["Month"], monthly_revenue["Total_Revenue_GBP"],
                alpha=0.15, color="#003f5c")
ax.set_title("Monthly Revenue Trend (Jan–Jun 2024)", fontsize=14, fontweight="bold")
ax.set_xlabel("Month")
ax.set_ylabel("Revenue (£)")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"£{x:,.0f}"))
ax.tick_params(axis="x", rotation=15)
ax.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.savefig("charts/monthly_revenue_trend.png", dpi=150)
plt.close()
print("✅ Saved: charts/monthly_revenue_trend.png")

# --- Chart 4: Revenue by Sales Rep (Horizontal Bar) ---
fig, ax = plt.subplots(figsize=(8, 5))
ax.barh(rep_revenue.index, rep_revenue.values,
        color=["#003f5c", "#2f4b7c", "#665191", "#a05195", "#d45087"])
ax.set_title("Total Revenue by Sales Representative", fontsize=14, fontweight="bold")
ax.set_xlabel("Revenue (£)")
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"£{x:,.0f}"))
ax.invert_yaxis()
plt.tight_layout()
plt.savefig("charts/revenue_by_rep.png", dpi=150)
plt.close()
print("✅ Saved: charts/revenue_by_rep.png")

print("\n🎉 Analysis complete! All charts saved to the /charts folder.")

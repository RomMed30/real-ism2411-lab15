# ISM2411 Lab 15 — Aggregate & Chart — Capstone Warm-up
# Run from the ism2411-lab15 folder:  python aggregate.py

import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

os.makedirs("charts", exist_ok=True)

df = pd.read_csv("data/clean_sales.csv")
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")

dollars = plt.FuncFormatter(lambda v, _: f"${v:,.0f}")
DARK = "#1f77b4"
LIGHT = "#a6c8e6"

print(f"Loaded {len(df):,} orders, total revenue ${df['revenue'].sum():,.2f}\n")


# Q1
# Business question: Which region brings in the most revenue?
region_df = df.dropna(subset=["region"])
by_region = (
    region_df.groupby("region")["revenue"].sum().reset_index()
    .sort_values("revenue", ascending=False)
)

colors = [DARK] + [LIGHT] * (len(by_region) - 1)
fig, ax = plt.subplots(figsize=(8, 5))
ax.bar(by_region["region"], by_region["revenue"], color=colors)
ax.set_title("Total Revenue by Region")
ax.set_xlabel("Region")
ax.set_ylabel("Revenue ($)")
ax.yaxis.set_major_formatter(dollars)
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=150)
plt.close()

top = by_region.iloc[0]
avg_region = by_region["revenue"].mean()
print(f"Q1: {top['region']} is the top region with ${top['revenue']:,.2f} in revenue, "
      f"{(top['revenue'] / avg_region - 1) * 100:.1f}% above the regional average.")
# South is the top region with $577,070.57 in revenue, 28.9% above the
# average region ($447,632.77).


# Q2
# Business question: Which months are strongest, and is there seasonality?
date_df = df.dropna(subset=["order_date"]).copy()
date_df["month"] = date_df["order_date"].dt.month
monthly = date_df.groupby("month")["revenue"].sum().reindex(range(1, 13), fill_value=0)

month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
               "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
fig, ax = plt.subplots(figsize=(9, 5))
ax.plot(monthly.index, monthly.values, marker="o", color=DARK, linewidth=2)
ax.axhline(monthly.mean(), color="gray", linestyle="--", linewidth=1, label="Monthly average")
ax.set_xticks(range(1, 13))
ax.set_xticklabels(month_names)
ax.set_title("Monthly Revenue Trend, 2025")
ax.set_xlabel("Month")
ax.set_ylabel("Revenue ($)")
ax.yaxis.set_major_formatter(dollars)
ax.legend()
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png", dpi=150)
plt.close()

peak_month = monthly.idxmax()
pct_above = (monthly.max() / monthly.mean() - 1) * 100
print(f"Q2: {month_names[peak_month - 1]} is the peak month with ${monthly.max():,.2f}, "
      f"{pct_above:.1f}% above the monthly average of ${monthly.mean():,.2f}.")
# December is the peak month with $195,214.59 in revenue, 30.3% above the
# monthly average of $149,816.28.


# Q3
# Business question: What does a typical order look like?
# Exercise 5: this chart uses sns.histplot instead of plt.hist. Seaborn took
# less code for a cleaner look: it styles the bars and axes automatically and
# adds a smooth density curve with one argument (kde=True), which plt.hist
# can't do without extra code.
# Matplotlib version it replaced:
#   ax.hist(orders["revenue"], bins=20, color="#1f77b4", edgecolor="white")
orders = df[df["revenue"] > 0]
mean_order = orders["revenue"].mean()
median_order = orders["revenue"].median()

fig, ax = plt.subplots(figsize=(8, 5))
sns.histplot(data=orders, x="revenue", bins=20, kde=True, color=DARK, ax=ax)
ax.axvline(mean_order, color="#d62728", linestyle="--", label=f"Mean ${mean_order:,.0f}")
ax.axvline(median_order, color="#2ca02c", linestyle="-", label=f"Median ${median_order:,.0f}")
ax.set_title("Distribution of Order Size")
ax.set_xlabel("Order Revenue ($)")
ax.set_ylabel("Number of Orders")
ax.xaxis.set_major_formatter(dollars)
ax.legend()
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png", dpi=150)
plt.close()

print(f"Q3: Median order ${median_order:,.2f}, mean order ${mean_order:,.2f}, "
      f"skew = {orders['revenue'].skew():.2f}")
# The median order is $148.99 and the mean is $403.92. The distribution is
# right-skewed: most orders are small, and a few large orders pull the mean up,
# so a business analyst should use the median to describe a typical order.


# Q4
# Business question: Which product categories bring in the most revenue?
# Chart choice: a horizontal bar chart, because product categories are
# separate groups compared on one number, and horizontal bars leave room for
# long category names like "Office Supplies". Bars are sorted largest to
# smallest so the ranking reads top to bottom.
by_category = df.groupby("product_category")["revenue"].sum().sort_values()

colors = [LIGHT] * (len(by_category) - 1) + [DARK]
fig, ax = plt.subplots(figsize=(9, 5))
ax.barh(by_category.index, by_category.values, color=colors)
ax.set_title("Total Revenue by Product Category")
ax.set_xlabel("Revenue ($)")
ax.set_ylabel("Product Category")
ax.xaxis.set_major_formatter(dollars)
plt.tight_layout()
plt.savefig("charts/q4_custom.png", dpi=150)
plt.close()

top_cat = by_category.idxmax()
print(f"Q4: {top_cat} brings in the most revenue (${by_category.max():,.2f}, "
      f"{by_category.max() / by_category.sum() * 100:.1f}% of total); "
      f"{by_category.idxmin()} brings in the least (${by_category.min():,.2f}).")
# Electronics brings in the most revenue at $588,741.47 (32.3% of the total),
# almost 5 times Paper, the lowest category at $121,178.65.


# Q6
region_stats = region_df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("order_id", "count"),
)
region_stats["avg_order_value"] = region_stats["total_revenue"] / region_stats["order_count"]
print("\nQ6:")
print(region_stats.sort_values("total_revenue", ascending=False).round(2))
# South has the most orders (1,465). North has the highest average order
# value at $423.57 per order.
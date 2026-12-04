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



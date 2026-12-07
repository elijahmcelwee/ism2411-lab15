"""
ISM2411 Lab 15 — Aggregate & Chart — Capstone Warm-up
Author: Elijah McElwee
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/clean_sales.csv")

# Turn order_date into real dates so we can pull out the month
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
print(df.shape)

# ── EXERCISE 1 ────────────────────────────────────────────────
# Q1: Which region brings in the most revenue?
revenue_by_region = df.groupby("region")["revenue"].sum().reset_index()
revenue_by_region = revenue_by_region.sort_values("revenue", ascending=False)
print(revenue_by_region)

# Blue marks the top region and gray marks the rest
bar_colors = ["tab:blue"] + ["tab:gray"] * (len(revenue_by_region) - 1)
plt.bar(revenue_by_region["region"], revenue_by_region["revenue"], color=bar_colors)
plt.title("The South brings in the most revenue")
plt.xlabel("Region")
plt.ylabel("Total revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=150, bbox_inches="tight")
plt.show()
plt.close()

# The South is the top region, with $610,185.68 in revenue.

# ── EXERCISE 2 ────────────────────────────────────────────────
# Q2: Which month brings in the most revenue?
df["month"] = df["order_date"].dt.month
monthly_revenue = df.groupby("month")["revenue"].sum()
print(monthly_revenue)
average_month = monthly_revenue.mean()
peak_month = int(monthly_revenue.idxmax())
pct_above = (monthly_revenue.max() / average_month - 1) * 100
print(f"Average month: ${average_month:,.2f}")
print(f"Peak month: {peak_month}, {pct_above:.1f}% above average")

plt.plot(monthly_revenue.index, monthly_revenue.values, marker="o")
plt.xticks(range(1, 13))
plt.title("Revenue peaks in December")
plt.xlabel("Month (1 = January)")
plt.ylabel("Total revenue ($)")
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png", dpi=150, bbox_inches="tight")
plt.show()
plt.close()

# December is the peak month, with revenue 25.9% above the monthly average.

# ── EXERCISE 3 ────────────────────────────────────────────────
# Q3: How big is a typical order?
print(f"Median order: ${df['revenue'].median():,.2f}")
print(f"Mean order: ${df['revenue'].mean():,.2f}")

plt.hist(df["revenue"], bins=20)
plt.title("Most orders are small, but a few are very large")
plt.xlabel("Order revenue ($)")
plt.ylabel("Number of orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png", dpi=150, bbox_inches="tight")
plt.show()
plt.close()

# The chart is right-skewed, so the median ($145) describes a typical order best.

# ── EXERCISE 4 ────────────────────────────────────────────────
# Q4: Which product categories lose the most money to returns?
# Negative revenue rows are returns
returns = df[df["revenue"] < 0]
returns_by_category = -returns.groupby("product_category")["revenue"].sum()
returns_by_category = returns_by_category.sort_values()
print(returns_by_category)
print(f"Electronics share of all returns: "
      f"{returns_by_category['Electronics'] / returns_by_category.sum() * 100:.1f}%")

# A bar chart fits because it compares amounts across categories
plt.barh(returns_by_category.index, returns_by_category.values)
plt.title("Electronics loses the most money to returns")
plt.xlabel("Money refunded for returns ($)")
plt.ylabel("Product category")
plt.tight_layout()
plt.savefig("charts/q4_custom.png", dpi=150, bbox_inches="tight")
plt.show()
plt.close()

# Electronics returns cost $13,659.87, which is 47.4% of all returns.

# ── EXERCISE 5 ────────────────────────────────────────────────
# Q3 again, drawn with Seaborn. This replaces the Exercise 3 PNG.
sns.histplot(data=df, x="revenue", bins=20)
plt.title("Most orders are small, but a few are very large")
plt.xlabel("Order revenue ($)")
plt.ylabel("Number of orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png", dpi=150, bbox_inches="tight")
plt.show()
plt.close()

# Difference: Seaborn reads the column by name and draws outlines between bars.

# ── EXERCISE 6 ────────────────────────────────────────────────
region_summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("order_id", "count"),
)
region_summary["avg_order_value"] = region_summary["total_revenue"] / region_summary["order_count"]
print(region_summary)

# The South has the most orders, with 1,465.
# The North has the highest average order value, at $459.07.

# ── REFLECTION ────────────────────────────────────────────────
# 1. Q1, Q2 and Q4 have titles that state the finding, so a reader
#    gets the point fast. The Q3 histogram is harder to read in 10
#    seconds because most orders fall in one or two bars. A log
#    scale or a cap on the x-axis would make the shape clearer.
#
# 2. Q1: The South drove $610,186 in revenue, which is 31.5% of the total.
#    Q2: December drove $200,429 in revenue, which is 25.9% above the
#        monthly average of $159,228.
#    Q3: The mean order is $412.76, which is 2.8 times the median of $145.
#
# 3. Pretty straightforward lab.

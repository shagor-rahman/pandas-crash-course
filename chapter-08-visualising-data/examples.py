"""Chapter 8: Visualising Data with pandas
Companion to Pandas Crash Course by Shagor Rahman.
Run from this folder. Examples are sequential.
"""

# %% 00 — Setup
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# %% 01 — Before creating charts, import both libraries (book p. 250)
import pandas as pd
import matplotlib.pyplot as plt

# %% 02 — Creating a basic chart in pandas requires very little code. (book p. 251)
df = pd.DataFrame({
    "sales": [100, 150, 120, 200]})
df.plot()
plt.show()

# %% 03 — Basic Line Chart (book p. 252)
sales = pd.DataFrame({
    "month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
    "revenue": [1000, 1200, 900, 1500, 1800, 1300]})
sales.plot(x="month", y="revenue")
plt.title("Monthly Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.show()

# %% 04 — Worked example (book p. 254)
products = pd.DataFrame({
    "month": ["Jan", "Feb", "Mar", "Apr"],
    "product_a": [500, 600, 450, 700],
    "product_b": [300, 400, 350, 500] })
products.plot(
    x="month",
    y=["product_a", "product_b"],
    style=["o-", "s--"])
plt.title("Product Performance Over Time")
plt.xlabel("Month")
plt.ylabel("Units Sold")
plt.show()

# %% 05 — Basic Bar Chart (book p. 257)
sales.plot(x="month", y="revenue", kind="bar")
plt.title("Monthly Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.show()

# %% 06 — Grouped Bar Chart (book p. 258)
products.plot(x="month", y=["product_a", "product_b"], kind="bar")
plt.title("Product Sales Comparison")
plt.xlabel("Month")
plt.ylabel("Units Sold")
plt.show()

# %% 07 — Stacked Bars (book p. 259)
products.plot(
    x="month",
    y=["product_a", "product_b"],
    kind="bar",
    stacked=True)
plt.title("Total Sales by Month (Stacked)")
plt.xlabel("Month")
plt.ylabel("Units Sold")
plt.show()

# %% 08 — Basic Histogram (book p. 261)
ages = pd.DataFrame({
    "age": [25, 32, 47, 51, 62, 28, 34, 45, 55, 48,
            31, 44, 57, 39, 41, 53, 29, 33, 49, 52]
                  })
ages["age"].plot(kind="hist", bins=5)
plt.title("Distribution of Customer Ages")
plt.xlabel("Age (years)")
plt.ylabel("Number of Customers")
plt.show()

# %% 09 — Basic Scatter Plot (book p. 264)
data = pd.DataFrame({
    "advertising": [100, 200, 300, 400, 500, 600, 700, 800],
    "sales": [10, 20, 25, 40, 45, 55, 60, 75]
})
data.plot(x="advertising", y="sales", kind="scatter")
plt.title("Advertising Spend vs. Sales")
plt.xlabel("Advertising ($)")
plt.ylabel("Sales (units)")
plt.show()

# %% 10 — Worked example (book p. 266)
data["region"] = [
    "North", "North", "South", "South",
    "East", "East", "West", "West"]
colours = {"North": "blue",
    "South": "green",
    "East": "orange",
    "West": "red"}
markers = {
    "North": "o",
    "South": "s",
    "East": "^",
    "West": "D"}
plt.figure(figsize=(8, 5))
for region, colour in colours.items():
    subset = data[data["region"] == region]
    plt.scatter(
        subset["advertising"],
        subset["sales"],
        color=colour,
        label=region, marker=markers[region])
plt.title("Advertising Spend vs. Sales by Region")
plt.xlabel("Advertising ($)")
plt.ylabel("Sales (units)")
plt.legend()
plt.show()

# %% 11 — Worked example (book p. 270)
sales.plot(x="month", y="revenue", kind="bar")
plt.title("Monthly Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.grid(axis="y", alpha=0.3)
plt.show()

# %% 12 — Save a chart (book p. 272)
sales.plot(x="month", y="revenue", kind="bar")
plt.title("Monthly Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.savefig("monthly_revenue.png", dpi=300, bbox_inches="tight")
plt.show()

# %% 13 — Worked example (book p. 273)
transactions = pd.DataFrame({
    "product": ["Laptop", "Mouse", "Laptop", "Keyboard", "Mouse", "Laptop"],
    "category": ["Electronics", "Accessories", "Electronics",
                 "Accessories", "Accessories", "Electronics"],
    "sales": [1200, 25, 1300, 45, 30, 1400]})
category_totals = transactions.groupby("category")["sales"].sum()
print(category_totals)

# %% 14 — Now, let’s create the chart (book p. 274)
category_totals.plot(kind="bar")
plt.title("Total Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales ($)")
plt.show()

# %% 15 — Worked example (book p. 277)
import numpy as np
numbers = np.random.default_rng(42).normal(
    loc=50, scale=10, size=100)

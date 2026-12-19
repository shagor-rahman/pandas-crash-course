"""Chapter 10: Bringing It All Together — A Mini Data Project
Companion to Pandas Crash Course by Shagor Rahman.
Run from this folder. Examples are sequential.
"""

# %% 00 — Setup
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# %% 01 — Worked example (book p. 361)
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
# Create sample sales data
print(np.random.seed(42))
dates = pd.date_range(start="2024-01-01", periods=100, freq="D")
categories = ["Electronics", "Clothing", "Home", "Books"]
products = {
    "Electronics": ["Laptop", "Mouse", "Keyboard"],
    "Clothing": ["Shirt", "Jeans", "Socks"],
    "Home": ["Lamp", "Towel", "Plate"],
    "Books": ["Novel", "Guide", "Journal"]}
data = []
for date in dates:
    for _ in range(np.random.randint(1, 6)):  # 1-5 transactions per day
        category = np.random.choice(categories)
        product = np.random.choice(products[category])
        data.append({
            "date": date,
            "category": category,
            "product": product,
            "units": np.random.randint(1, 4),
            "price": np.random.choice([25, 50, 75, 100, 150, 200])})
df = pd.DataFrame(data)
# Add a few missing values to make it realistic
df.loc[10, "price"] = None
df.loc[25, "category"] = None
df.loc[42, "units"] = None
# Save to CSV (so we can practice loading)
df.to_csv("sales_data.csv", index=False)
print("Sample dataset created and saved as 'sales_data.csv'")

# %% 02 — We start by importing pandas and reading the dataset. (book p. 363)
import pandas as pd
import matplotlib.pyplot as plt
# Load the data
df = pd.read_csv("sales_data.csv")

# %% 03 — Worked example (book p. 364)
# Look at first few rows
print("FIRST 5 ROWS:")
print(df.head())
print("\n" + "="*50)
# Check structure and data types
print("\nDATASET INFO:")
df.info()
print("\n" + "="*50)
# Statistical summary
print("\nSTATISTICAL SUMMARY:")
print(df.describe())

# %% 04 — Worked example (book p. 367)
# Count missing values in each column
print("MISSING VALUES:")
print(df.isna().sum())

# %% 05 — Worked example (book p. 368)
# Create a product-to-category mapping
product_category = {}
for category, product_list in products.items():
    for product in product_list:
        product_category[product] = category
# Recover missing categories
df["category"] = df["category"].fillna(
    df["product"].map(product_category))
# Remove transactions with missing units or prices
df = df.dropna(subset=["units", "price"]).copy()
# Convert numerical columns to integers
df["units"] = df["units"].astype(int)
df["price"] = df["price"].astype(int)
# Verify the cleaned dataset
print("\nAFTER CLEANING:")
print(df.isna().sum())
print(f"\nRemaining transactions: {len(df)}")

# %% 06 — Dates are especially important to handle correctly. (book p. 370)
# Convert date column to datetime
df["date"] = pd.to_datetime(df["date"])
# Extract useful components
df["year"] = df["date"].dt.year
df["month"] = df["date"].dt.month
df["day_of_week"] = df["date"].dt.day_name()
# Verify the changes
print(df[["date", "year", "month", "day_of_week"]].head())

# %% 07 — Worked example (book p. 371)
# Calculate total sale amount
df["total"] = df["units"] * df["price"]
print(df[["product", "units", "price", "total"]].head())

# %% 08 — Sorting helps you see trends and understand order. (book p. 372)
# Sort by date
df = df.sort_values(by="date", kind="stable")
# Reset index after sorting
df.reset_index(drop=True)
print(df.head())

# %% 09 — Suppose you want to focus on a specific category. (book p. 372)
# Filter for Electronics only
electronics = df[df["category"] == "Electronics"]
print(f"Electronics transactions: {len(electronics)}")
print(electronics.head())
# Filter for high-value transactions
high_value = df[df["total"] > 200]
print(f"\nHigh-value transactions: {len(high_value)}")

# %% 10 — Worked example (book p. 374)
# Total sales by category
sales_by_category = df.groupby("category")["total"].sum().sort_values(ascending=False)
print("SALES BY CATEGORY:")
print(sales_by_category)
print("\n" + "="*50)
# Average transaction value by category
avg_by_category = df.groupby("category")["total"].mean().sort_values(ascending=False)
print("AVERAGE TRANSACTION BY CATEGORY:")
print(avg_by_category.round(2))
print("\n" + "="*50)
# Calculate multiple statistics at once
stats_by_category = df.groupby("category").agg(
    total_sales=("total", "sum"),
    avg_transaction=("total", "mean"),
    num_transactions=("total", "count"),
    units_sold=("units", "sum")).round(2)
print("SUMMARY STATISTICS BY CATEGORY:")
print(stats_by_category)

# %% 11 — Worked example (book p. 376)
# Set date as index
df_time = df.set_index("date")
# Calculate daily sales
daily_sales = df_time.resample("D")["total"].sum()
# Calculate monthly sales
monthly_sales = df_time.resample("ME")["total"].sum()
# Calculate average daily sales by weekday
dow_sales = daily_sales.groupby(
    daily_sales.index.day_name()
).mean().sort_values(ascending=False)
print("TOP 5 DAYS BY SALES:")
print(daily_sales.sort_values(ascending=False).head())
print("\nMONTHLY SALES:")
print(monthly_sales)
print("\nAVERAGE DAILY SALES BY DAY OF WEEK:")
print(dow_sales.round(2))

# %% 12 — Chart 1: Total Sales by Category (book p. 379)
sales_by_category.plot(kind="bar", color="gray", rot=45)
plt.title("Total Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales ($)")
plt.tight_layout()
plt.show()

# %% 13 — Chart 2: Daily Sales Trend (book p. 380)
daily_sales.plot(color="black")
plt.title("Daily Sales Trend")
plt.xlabel("Date")
plt.ylabel("Sales ($)")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()

# %% 14 — Chart 3: Average Daily Sales by Day of Week (book p. 381)
dow_sales.plot(kind="bar", color="gray", rot=45)
plt.title("Average Daily Sales by Day of Week")
plt.xlabel("Day")
plt.ylabel("Average Daily Sales ($)")
plt.tight_layout()
plt.show()

# %% 15 — Chart 4: Distribution of Transaction Values (book p. 382)
df["total"].plot(
    kind="hist",
    bins=20,
    color="gray",
    edgecolor="black")
plt.title("Distribution of Transaction Values")
plt.xlabel("Transaction Amount ($)")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()

# %% 16 — Finally, save your work so it can be shared or used later. (book p. 384)
# Save the cleaned dataset
df.to_csv("cleaned_sales_data.csv", index=False)
# Save summary reports
sales_by_category.to_csv("sales_by_category.csv")
daily_sales.to_csv("project_daily_sales.csv")
monthly_sales.to_csv("project_monthly_sales.csv")
# Save a complete Excel report
with pd.ExcelWriter("sales_report.xlsx",
                    engine="openpyxl") as writer:
    df.to_excel(
        writer, sheet_name="All Transactions", index=False)
    sales_by_category.to_excel(
        writer, sheet_name="Sales by Category")
    daily_sales.to_excel(
        writer, sheet_name="Daily Sales"  )
    monthly_sales.to_excel(
        writer, sheet_name="Monthly Sales")
    dow_sales.round(2).to_excel(
        writer, sheet_name="Weekday Patterns" )
print("All results saved successfully!")

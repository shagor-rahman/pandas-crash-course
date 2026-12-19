"""Chapter 7: Combining Data with Merge, Join and Concat
Companion to Pandas Crash Course by Shagor Rahman.
Run from this folder. Examples are sequential.
"""

# %% 00 — Setup
import pandas as pd

# %% 01 — Basic Merge Example (book p. 219)
import pandas as pd
# Customer data
customers = pd.DataFrame({
    "customer_id": [1, 2, 3],
    "name": ["Alice", "Bob", "Charlie"]
})
# Order data
orders = pd.DataFrame({
    "customer_id": [1, 2, 1],
    "order_total": [200, 150, 300]
})
# Merge on the common key
merged = pd.merge(customers, orders, on="customer_id")
print(merged)

# %% 02 — Worked example (book p. 222)
orders_extended = pd.DataFrame({
    "customer_id": [1, 2, 1, 4],
    "order_total": [200, 150, 300, 100]
})
print(orders_extended)

# %% 03 — Inner Join (Default) (book p. 223)
inner = pd.merge(
    customers, orders_extended,
    on="customer_id", how="inner")
print(inner)

# %% 04 — Left Join (book p. 223)
left = pd.merge(
    customers, orders_extended,
    on="customer_id", how="left")
print(left)

# %% 05 — Right Join (book p. 224)
# Keep all orders, including unmatched orders
right = pd.merge(
    customers, orders_extended,
    on="customer_id", how="right")
print(right)

# %% 06 — Outer Join (book p. 225)
# Keep all records from both tables
outer = pd.merge(
    customers, orders_extended,
    on="customer_id", how="outer")
print(outer)

# %% 07 — Worked example (book p. 227)
orders_renamed = pd.DataFrame({
    "id": [1, 2, 1],
    "order_total": [200, 150, 300]})
merged = pd.merge(customers, orders_renamed,
                  left_on="customer_id",
                  right_on="id")
print(merged)

# %% 08 — Worked example (book p. 228)
merged = merged.drop(columns=["id"])

# %% 09 — Vertical Concatenation (Stacking Rows) (book p. 228)
# January sales
jan = pd.DataFrame({
    "product": ["Laptop", "Mouse"],
    "sales": [100, 200]})
# February sales
feb = pd.DataFrame({
    "product": ["Keyboard", "Monitor"],
    "sales": [150, 250]})
# Stack them vertically
combined = pd.concat([jan, feb])
print(combined)

# %% 10 — Worked example (book p. 230)
combined = pd.concat([jan, feb], ignore_index=True)
print(combined)

# %% 11 — Sometimes you want to add columns side by side (book p. 230)
# First half of customer data
names = pd.DataFrame({
    "customer_id": [1, 2, 3],
    "name": ["Alice", "Bob", "Charlie"]
})
# Second half (matching index labels)
cities = pd.DataFrame({
    "city": ["New York", "Paris", "Tokyo"]
})
# Combine horizontally
combined = pd.concat([names, cities], axis=1)
print(combined)

# %% 12 — Worked example (book p. 232)
# Set customer_id as the index
customers_idx = customers.set_index("customer_id")
# Set customer_id as the index in orders too
orders_idx = orders.set_index("customer_id")
# Join based on index
result = customers_idx.join(orders_idx, how="left")
print(result)

# %% 13 — Step 1: Load the Data (book p. 235)
import pandas as pd
customers = pd.read_csv("customers.csv")
orders = pd.read_csv("orders.csv")
products = pd.read_csv("products.csv")
print(f"Customers: {len(customers)} rows")
print(f"Orders: {len(orders)} rows")
print(f"Products: {len(products)} rows")

# %% 14 — Worked example (book p. 235)
orders_with_products = pd.merge(
    orders, products,
    on="product_id", how="left")
print(orders_with_products)

# %% 15 — Worked example (book p. 236)
full_data = pd.merge(
    orders_with_products, customers,
    on="customer_id", how="left")
print(full_data)

# %% 16 — Using the filtering techniques introduced in Chapter 3 (book p. 237)
electronics = full_data[
    full_data["category"] == "Electronics"]
print(electronics)

# %% 17 — Worked example (book p. 238)
customer_spending = (
    electronics.groupby(
        ["customer_id", "name"])["total"]
    .sum()
    .reset_index()
    .sort_values("total", ascending=False))
print("Top electronics customers:")
print(customer_spending)

# %% 18 — Save the electronics customer summary (book p. 239)
customer_spending.to_csv("top_electronics_customers.csv", index=False)
print("Results saved!")

# %% 19 — Fix: Print both columns first to verify (book p. 240)
# Companion setup for the following merge diagnostics
df1 = pd.DataFrame({"key_column": [1, 2], "key": [1, 2], "value": [10, 20]})
df2 = pd.DataFrame({"key_column": [1, 3], "key": ["1", "3"], "value": [30, 40]})
print(df1["key_column"].head())
print(df2["key_column"].head())

# %% 20 — Worked example (book p. 240)
# Match key types before merging.
df2["key"] = df2["key"].astype(int)
merged = pd.merge(df1, df2, on="key", suffixes=("_left", "_right"))

# %% 21 — Worked example (book p. 240)
# Fix mismatched types
df2["key"] = df2["key"].astype(int)  # Convert to match

# %% 22 — Worked example (book p. 241)
left_df, right_df = df1, df2
# Use a left join to preserve all rows from the left DataFrame
merged = pd.merge(left_df, right_df, on="key", how="left")

# %% 23 — Worked example (book p. 242)
print(customers["customer_id"].is_unique)

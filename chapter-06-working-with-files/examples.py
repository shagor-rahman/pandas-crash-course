"""Chapter 6: Working with Files (Input and Output)
Companion to Pandas Crash Course by Shagor Rahman.
Run from this folder. Examples are sequential.
"""

# %% 00 — Setup
import pandas as pd

# %% 01 — Worked example (book p. 173)
df = pd.DataFrame({
    "Name": ["Alice", "Bob", "Charlie"],
    "Age": [25, 30, 35]
})

# %% 02 — Write the following code (book p. 176)
import pandas as pd
df = pd.read_csv("people.csv")
print(df.head())

# %% 03 — The Power of pd.read_csv() (book p. 176)
import pandas as pd
df = pd.read_csv("people.csv")

# %% 04 — Worked example (book p. 177)
# Example paths only: replace YourName and uncomment the relevant line.
# Windows: pd.read_csv("C:/Users/YourName/Desktop/people.csv")
# macOS: pd.read_csv("/Users/YourName/Desktop/people.csv")
# Linux: pd.read_csv("/home/YourName/Desktop/people.csv")
# Portable version (when the file is beside your notebook):
df = pd.read_csv("people.csv")

# %% 05 — If you're ever unsure where Python is searching for files (book p. 178)
import os
print(os.getcwd())
# This shows your current working directory

# %% 06 — Loading it is straightforward (book p. 179)
sales = pd.read_csv("sales_data.csv")
print("First few rows:")
print(sales.head())
print("\nDataset info:")
sales.info()

# %% 07 — Fix: Tell pandas there are no headers (book p. 181)
df = pd.read_csv("data_no_header.csv", header=None)
print(df)

# %% 08 — Even better: Give them meaningful names (book p. 182)
df = pd.read_csv("data_no_header.csv",
                 names=["Name", "Age", "City"])
print(df)

# %% 09 — Fix: Specify the separator (book p. 183)
# Tab-separated
df = pd.read_csv("data.tsv", sep="\t")
# Pipe-separated
df = pd.read_csv("data_pipe.csv", sep="|")
# Semicolon-separated
df = pd.read_csv("data_semicolon.csv", sep=";")
print(df)

# %% 10 — Fix: Skip those rows (book p. 185)
df = pd.read_csv("sales_with_notes.csv", skiprows=3)
print(df.head())

# %% 11 — Fix: Load just a sample first (book p. 185)
# Load only the first 100 rows for testing
sample = pd.read_csv("huge_file.csv", nrows=100)
# Once you've confirmed the structure, load more or all

# %% 12 — Worked example (book p. 186)
for chunk in pd.read_csv("huge_file.csv", chunksize=1000):
   print(chunk.shape)

# %% 13 — Basic Excel Reading (book p. 190)
# Read an Excel file
df = pd.read_excel("sales_report.xlsx")
print(df.head())

# %% 14 — See what sheets are available (book p. 191)
# List all sheet names
excel_file = pd.ExcelFile("sales_report.xlsx")
print(excel_file.sheet_names)

# %% 15 — Let’s load our February Sales worksheet (book p. 191)
# Load only the February worksheet
feb_sales = pd.read_excel(
    "sales_report.xlsx",
    sheet_name="February Sales")
print(feb_sales)

# %% 16 — Use position to load a specific worksheet (book p. 192)
# Load the first worksheet
first_sheet = pd.read_excel(
    "sales_report.xlsx", sheet_name=0)

# %% 17 — Load multiple sheets at once (book p. 192)
# Load all worksheets into a dictionary
all_sheets = pd.read_excel(
    "sales_report.xlsx", sheet_name=None)
# Access individual worksheets
jan_data = all_sheets["January Sales"]
feb_data = all_sheets["February Sales"]
print(jan_data)

# %% 18 — Understanding the index Parameter (book p. 193)
# Save WITHOUT the index column
sales.to_csv("sales_export.csv", index=False)

# %% 19 — Worked example (book p. 194)
# Remove rows containing missing values
df_cleaned = sales.dropna().copy()
# Calculate total sales revenue
df_cleaned["Total"] = (
    df_cleaned["Price"] *
    df_cleaned["Units Sold"])
print(df_cleaned)
# Save to CSV
df_cleaned.to_csv("cleaned_sales_data.csv",
                  index=False)

# %% 20 — Basic Excel save (book p. 196)
df_cleaned.to_excel("cleaned_data.xlsx", index=False)

# %% 21 — Multiple sheets in one file (book p. 196)
with pd.ExcelWriter("monthly_report.xlsx") as writer:
    all_sheets["January Sales"].to_excel(
        writer, sheet_name="January", index=False)
    all_sheets["February Sales"].to_excel(
        writer, sheet_name="February", index=False)
    all_sheets["Summary"].to_excel(
        writer, sheet_name="Summary", index=False)

# %% 22 — Worked example (book p. 199)
import pandas as pd
print("Loading data...")
customers = pd.read_csv("customer_orders.csv")
# Inspect the dataset
print(f"Loaded {len(customers)} rows")
print(customers.head())

# %% 23 — Let's identify and remove rows containing missing values. (book p. 200)
print("Cleaning data...")
# Check for missing values
print("Missing values before cleaning:")
print(customers.isnull().sum())
# Remove rows containing missing values
customers_clean = customers.dropna().copy()
print(f"\nAfter cleaning: "
      f"{len(customers_clean)} rows remain")
print(customers_clean)

# %% 24 — Total spent = Quantity × Unit price (book p. 203)
# Calculate the total for each order
customers_clean["total_spent"] = (
    customers_clean["quantity"] *
    customers_clean["price"])
print(customers_clean)

# %% 25 — Worked example (book p. 204)
# Group orders by customer and calculate total spending
customer_totals = (
customers_clean.groupby("customer_name")["total_spent"]
    .sum()
    .reset_index())
# Sort customers by total spending
customer_totals = customer_totals.sort_values(
    "total_spent", ascending=False)
print("Total spending by customer:")
print(customer_totals)

# %% 26 — Worked example (book p. 205)
print("Saving results...")
# Save the detailed customer orders
customers_clean.to_csv(
    "cleaned_customer_data.csv", index=False)
# Save the customer summary report
customer_totals.to_excel(
    "customer_summary.xlsx",
    index=False,
    sheet_name="Customer Totals")
print("Done! Files saved:")
print(" - cleaned_customer_data.csv")
print(" - customer_summary.xlsx")

# %% 27 — Quick diagnostic (book p. 209)
import os
print(os.getcwd())  # Shows where Python is looking
print(os.listdir()) # Shows files in current folder

# %% 28 — Mistake 3: Reading Excel and Forgetting the Sheet (book p. 210)
# This loads the FIRST sheet. Use the included workbook as an example.
df = pd.read_excel("sales_report.xlsx")
# Choose the sheet explicitly when needed.
df = pd.read_excel("sales_report.xlsx", sheet_name="February Sales")

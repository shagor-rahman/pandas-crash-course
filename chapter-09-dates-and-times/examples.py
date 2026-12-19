"""Chapter 9: Working with Dates and Time Data
Companion to Pandas Crash Course by Shagor Rahman.
Run from this folder. Examples are sequential.
"""

# %% 00 — Setup
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# %% 01 — Quick Check: Is Your Column Datetime? (book p. 285)
import pandas as pd
# Create sample data with dates as text
df = pd.DataFrame({
    "date": ["2024-01-15", "2024-01-20", "2024-01-25"],
    "sales": [100, 150, 130]
})
# Check data types
df.info()

# %% 02 — Basic Conversion (book p. 286)
# Convert the date column from text to datetime
df["date"] = pd.to_datetime(df["date"])
# Check the result
df.info()

# %% 03 — Worked example (book p. 287)
mixed_dates = pd.DataFrame({
    "date": [
        "2024-01-15",
        "03/12/2023",
        "July 5, 2022",
        "2024-01-20 14:30"
    ]})
mixed_dates["date"] = pd.to_datetime(
    mixed_dates["date"],
    format="mixed",
    dayfirst=False)
print(mixed_dates)

# %% 04 — Specifying a Date Format (book p. 289)
date = pd.to_datetime(
    "03/12/2023",
    format="%d/%m/%Y")
print(date)

# %% 05 — Sometimes you'll have invalid dates (book p. 290)
# Dataset with a problem
problem_dates = pd.DataFrame({
    "date": ["2024-01-15", "not a date", "2024-01-20"]
})
# This following line raises an error!
# problem_dates["date"] = pd.to_datetime(problem_dates["date"])

# %% 06 — Worked example (book p. 290)
problem_dates["date"] = pd.to_datetime(problem_dates["date"], errors="coerce")
print(problem_dates)

# %% 07 — Basic Extractions (book p. 291)
# Create sample data
df = pd.DataFrame({
    "date": pd.to_datetime(["2024-01-15", "2024-03-20", "2024-07-04"]),
    "sales": [100, 150, 130]})
# Extract date components
df["year"] = df["date"].dt.year
df["month"] = df["date"].dt.month
df["day"] = df["date"].dt.day
df["day_name"] = df["date"].dt.day_name()
df["quarter"] = df["date"].dt.quarter
df["week"] = df["date"].dt.isocalendar().week
print(df)

# %% 08 — Worked example (book p. 292)
# Average sales by month
monthly_avg = df.groupby("month")["sales"].mean()
# Busiest day of the week
weekday_totals = df.groupby("day_name")["sales"].sum()
# Which quarter performs best?
quarter_totals = df.groupby("quarter")["sales"].sum()
print(monthly_avg)

# %% 09 — How to Set Date as Index (book p. 294)
# Convert to datetime first (if not already)
df["date"] = pd.to_datetime(df["date"])
# Set date as the index
df.set_index("date", inplace=True)
print(df.head())

# %% 10 — If you need the date back as a regular column (book p. 295)
df.reset_index(inplace=True)
print(df)

# %% 11 — Date) (book p. 296)
# Set date as index first
df.set_index("date", inplace=True)
df.sort_index(inplace=True)
# Filter between two dates
jan_to_mar = df.loc["2024-01-01":"2024-03-31"]
print(jan_to_mar)

# %% 12 — Method 2: Filtering with Conditions (book p. 297)
# Return the date index to a regular column
df.reset_index(inplace=True)
# All dates after a certain point
recent = df[df["date"] > "2024-06-01"]
# Dates in March
march_data = df[df["date"].dt.month == 3]
# Dates from 2024
data_2024 = df[df["date"].dt.year == 2024]
print("Recent dates:")
print(recent)
print("\nMarch data:")
print(march_data)
print("\nData from 2024:")
print(data_2024)

# %% 13 — Method 3: Multiple Conditions (book p. 298)
# Dates in Q1 of 2024
q1_2024 = df[
    (df["date"] >= "2024-01-01") &
    (df["date"] < "2024-04-01")]
print(q1_2024)

# %% 14 — Worked example (book p. 299)
import pandas as pd
import matplotlib.pyplot as plt
df = pd.DataFrame({
    "date": ["2024-01-03", "2024-01-01",
             "2024-01-04", "2024-01-02"],
    "sales": [300, 100, 400, 200]})
# Convert dates to datetime
df["date"] = pd.to_datetime(df["date"])
print(df)

# %% 15 — Worked example (book p. 300)
df_sorted = df.sort_values("date")
print(df_sorted)

# %% 16 — If the date is used as the DataFrame index, use (book p. 301)
df_indexed = df.set_index("date")
df_indexed = df_indexed.sort_index()
print(df_indexed)

# %% 17 — Before Sorting (book p. 302)
df.plot(x="date", y="sales", marker="o")
plt.title("Sales Before Sorting")
plt.xlabel("Date")
plt.ylabel("Sales")
plt.tight_layout()
plt.show()

# %% 18 — After Sorting (book p. 303)
df_sorted.plot(x="date", y="sales", marker="o")
plt.title("Sales After Sorting")
plt.xlabel("Date")
plt.ylabel("Sales")
plt.tight_layout()
plt.show()

# %% 19 — Basic Resampling Example (book p. 305)
# Create daily sales data for 30 consecutive days
dates = pd.date_range(start="2024-01-01", periods=30, freq="D")
daily_sales = pd.DataFrame({
    "sales": [100 + i * 5 for i in range(30)]  # Increasing sales
}, index=dates)
print("First few days:")
print(daily_sales.head())
# Resample to weekly totals
weekly_sales = daily_sales.resample("W").sum()
print("\nWeekly totals:")
print(weekly_sales)

# %% 20 — Different Aggregations (book p. 307)
# Weekly average sales
weekly_avg = daily_sales.resample("W").mean()
# Count recorded daily sales values per week
weekly_count = daily_sales.resample("W").count()
# Maximum daily sales within each week
weekly_max = daily_sales.resample("W").max()
# Multiple aggregations at once
weekly_stats = daily_sales["sales"].resample("W").agg(
    ["sum", "mean", "max", "count"])
print(weekly_stats)

# %% 21 — Real-World Example: Monthly Sales Analysis (book p. 308)
import numpy as np
rng = np.random.default_rng(42)
sales_data = pd.DataFrame({
    "date": pd.date_range(
        start="2023-01-01",
        periods=365,
        freq="D" ),
    "sales": rng.integers(50, 200, 365)
})
sales_data.set_index("date", inplace=True)
monthly_sales = sales_data.resample("ME").sum()
print(monthly_sales.head())
quarterly_avg = sales_data.resample("QE").mean()

# %% 22 — Basic Date Range (book p. 310)
# Create 10 consecutive days
dates = pd.date_range(start="2024-01-01", periods=10, freq="D")
print(dates)

# %% 23 — Worked example (book p. 311)
# Weekdays only (Monday to Friday)
weekdays = pd.date_range(start="2024-01-01", periods=10, freq="B")
# Every other day
every_other = pd.date_range(start="2024-01-01", periods=10, freq="2D")
# Monthly first day
month_starts = pd.date_range(start="2024-01-01", periods=6, freq="MS")
# Hourly
hourly = pd.date_range(start="2024-01-01", periods=24, freq="h")
print(weekdays)
print(every_other)
print(month_starts)
print(hourly)

# %% 24 — Using Date Ranges in a DataFrame (book p. 312)
# Create a complete DataFrame with generated dates
dates = pd.date_range(start="2024-01-01", periods=30, freq="D")
df = pd.DataFrame({
    "date": dates,
    "value": range(30)
})
df.set_index("date", inplace=True)
print(df)

# %% 25 — Worked example (book p. 315)
# Create sample data with start and end dates
projects = pd.DataFrame({
    "project": ["A", "B", "C"],
    "start": pd.to_datetime(["2024-01-01", "2024-01-15", "2024-02-01"]),
    "end": pd.to_datetime(["2024-01-10", "2024-01-25", "2024-02-20"])})
# Calculate duration in days
projects["duration_days"] = (projects["end"] - projects["start"]).dt.days
print(projects)

# %% 26 — Worked example (book p. 316)
import pandas as pd
import numpy as np
# Create daily data for 10 days
dates = pd.date_range(start="2024-01-01", periods=10, freq="D")
sales_data = pd.DataFrame({
    "sales": [100 + i * 10 for i in range(10)]}, index=dates)
# Remove a few days to create a gap (simulating missing data)
sales_data = pd.concat([
    sales_data.iloc[:5],      # Jan 1-5
    sales_data.iloc[8:]       # Jan 9-10 (skipping Jan 6-8)
])
print("Original data with gap:")
print(sales_data)

# %% 27 — Worked example (book p. 318)
# First, ensure data is sorted chronologically
sales_data.sort_index(inplace=True)
# Method: Use .shift() to compare each row with the previous one
sales_data["previous_date"] = sales_data.index.to_series().shift(1)
sales_data["days_since_last"] = (sales_data.index - sales_data["previous_date"]).dt.days
print(sales_data)

# %% 28 — Worked example (book p. 320)
# Cleaner approach using diff()
sales_data["days_since_last"] = sales_data.index.to_series().diff().dt.days
print(sales_data[["sales", "days_since_last"]])

# %% 29 — Worked example (book p. 321)
# Find all gaps larger than 1 day
gaps = sales_data[sales_data["days_since_last"] > 1]
print(f"Found {len(gaps)} gaps in the data:")
print(gaps[["days_since_last"]])

# %% 30 — Worked example (book p. 322)
# Create sample dates
start_date = pd.to_datetime("2024-01-01")
end_date = pd.to_datetime("2024-03-15")
time_diff = end_date - start_date
# Difference in various units
diff_days = time_diff.days
diff_seconds = time_diff.total_seconds()
diff_hours = diff_seconds / 3600
diff_weeks = diff_seconds / (7 * 24 * 3600)
print(f"From {start_date.date()} to {end_date.date()}:")
print(f"  Days: {diff_days}")
print(f"  Hours: {diff_hours:.1f}")
print(f"Weeks: {diff_weeks:.2f}")
print(f"  Seconds: {diff_seconds}")

# %% 31 — Here's an approximation (book p. 323)
# Approximate months (not exact due to varying month lengths)
diff_months = (end_date.year - start_date.year) * 12 + (end_date.month - start_date.month)
print(f"Difference in calendar months: {diff_months}")

# %% 32 — Worked example (book p. 324)
import pandas as pd
start_date = pd.Timestamp("2024-01-15")
end_date = pd.Timestamp("2024-03-20")
# Calculate the difference in days
difference = end_date - start_date
# Approximate months using 30 days per month
months = difference.days // 30
print("Approximate months:", months)

# %% 33 — Worked example (book p. 327)
import pandas as pd
import numpy as np
rng = np.random.default_rng(42)
sample_sales = pd.DataFrame({
    "date": pd.date_range(
        start="2023-01-01",
        periods=365,
        freq="D" ),
    "sales": rng.integers(50, 200, 365)})
sample_sales.to_csv("daily_sales.csv", index=False)
print("Sample dataset created.")
print(sample_sales.head())

# %% 34 — Worked example (book p. 329)
import pandas as pd
import matplotlib.pyplot as plt
# Load the CSV file
df = pd.read_csv("daily_sales.csv")
# Convert the date column to datetime
df["date"] = pd.to_datetime(df["date"])
# Set the date column as the index
df.set_index("date", inplace=True)
# Sort the records chronologically
df.sort_index(inplace=True)
# Inspect the dataset
print(f"Data from {df.index.min().date()} "
      f"to {df.index.max().date()}")
print(f"Total days: {len(df)}")
print(df.head())

# %% 35 — Worked example (book p. 331)
df["year"] = df.index.year
df["month"] = df.index.month
df["day_name"] = df.index.day_name()
df["quarter"] = df.index.quarter
print(df.head())

# %% 36 — Worked example (book p. 332)
# Calculate monthly sales totals
monthly_sales = df.resample("ME")["sales"].sum()
# Convert the index into a regular column
monthly_sales = monthly_sales.reset_index()
# Extract month names
monthly_sales["month_name"] = (
    monthly_sales["date"].dt.month_name())
# Display monthly totals
print(monthly_sales)

# %% 37 — Chapter 5 to identify the strongest months. (book p. 333)
top_months = monthly_sales.sort_values(
    "sales", ascending=False).head(3)
print("Top 3 months:")
print(top_months)

# %% 38 — Worked example (book p. 334)
weekday_pattern = (
    df.groupby("day_name")["sales"].mean()
    .sort_values(ascending=False))
print("Average sales by day:")
print(weekday_pattern.round(2))

# %% 39 — Number of recorded daily sales values. (book p. 337)
quarterly = df.resample("QE")["sales"].agg(
    ["sum", "mean", "count"])
print("Quarterly summary:")
print(quarterly.round(2))

# %% 40 — Q4. (book p. 338)
previous_quarter = quarterly["sum"].iloc[-2]
latest_quarter = quarterly["sum"].iloc[-1]
percentage_change = (
    (latest_quarter - previous_quarter)
    / previous_quarter) * 100
print(f"Previous quarter: ${previous_quarter}")
print(f"Latest quarter: ${latest_quarter}")
print(f"Percentage change: {percentage_change:.2f}%")

# %% 41 — Worked example (book p. 339)
df["sales"].plot(kind="line", figsize=(8, 4))
plt.title("Daily Sales Trend")
plt.xlabel("Date")
plt.ylabel("Sales ($)")
plt.show()

# %% 42 — Worked example (book p. 340)
monthly_sales.plot(
    x="month_name",
    y="sales",
    kind="bar",
    figsize=(8, 4),
    legend=False,
    rot=45)
plt.title("Monthly Sales Totals")
plt.xlabel("Month")
plt.ylabel("Total Sales ($)")
plt.show()

# %% 43 — Chart 3: Average Sales by Day of the Week (book p. 342)
weekday_pattern.plot(
    kind="bar",
    figsize=(8, 4),
    rot=45)
plt.title("Average Sales by Day of the Week")
plt.xlabel("Day")
plt.ylabel("Average Sales ($)")
plt.show()

# %% 44 — Worked example (book p. 343)
quarterly["sum"].plot(
    kind="bar",
    figsize=(8, 4),
    rot=45)
plt.title("Quarterly Sales Totals")
plt.xlabel("Quarter Ending")
plt.ylabel("Total Sales ($)")
plt.show()

# %% 45 — Worked example (book p. 344)
monthly_sales.to_csv(
    "monthly_sales_summary.csv",
    index=False)
print("Analysis complete. Summary saved.")

# %% 46 — Consider the following dataset (book p. 347)
import pandas as pd
df = pd.DataFrame({
    "date": ["20/01/2024", "05/02/2024", "10/01/2024"],
    "sales": [150, 200, 100]})
# WRONG: Comparing dates as strings
# print(df[df["date"] > "15/01/2024"])
# RIGHT: Convert to datetime before filtering
df["date"] = pd.to_datetime(
    df["date"], format="%d/%m/%Y")
print(df[df["date"] > "2024-01-15"])

# %% 47 — Worked example (book p. 349)
# WRONG: The DataFrame has an ordinary row index
# df.resample("ME")["sales"].sum()

# %% 48 — Method 1: Set the Date Column as the Index (book p. 349)
df_indexed = df.set_index("date")
print(df_indexed.resample("ME")["sales"].sum())

# %% 49 — Method 2: Specify the Date Column Using on= (book p. 349)
print(df.resample("ME", on="date")["sales"].sum())

# %% 50 — Worked example (book p. 350)
mixed_dates = pd.DataFrame({
      "date": ["2024-01-15", "January 20, 2024", "25/01/2024"]})
# WRONG: Assuming all dates follow the same format
# mixed_dates["date"] = pd.to_datetime(mixed_dates["date"])
# RIGHT: Allow individual date format inference
mixed_dates["date"] = pd.to_datetime( mixed_dates["date"],
format="mixed",    dayfirst=True)
print(mixed_dates)

# %% 51 — Worked example (book p. 351)
invalid_dates = pd.DataFrame({
     "date": ["2024-01-15", "not a date",
               "2024-01-25"]})
# WRONG: An invalid date causes a conversion error
# invalid_dates["date"] = pd.to_datetime(invalid_dates["date"])
# RIGHT: Convert invalid dates to NaT
invalid_dates["date"] = pd.to_datetime(
    invalid_dates["date"],
    errors="coerce")
print(invalid_dates)

# %% 52 — Worked example (book p. 352)
import matplotlib.pyplot as plt
# WRONG: Plotting data without sorting by date
df.plot(x="date", y="sales")
plt.title("Sales Before Sorting")
plt.show()
# RIGHT: Sort chronologically before plotting
df_sorted = df.sort_values("date")
df_sorted.plot(x="date", y="sales")
plt.title("Sales After Sorting")
plt.xlabel("Date")
plt.ylabel("Sales ($)")
plt.show()

# %% 53 — Worked example (book p. 354)
# Month-end labels
month_end = df_indexed.resample("ME")["sales"].sum()
print(month_end)

# %% 54 — Month-start labels (book p. 355)
month_start = df_indexed.resample("MS")["sales"].sum()
print(month_start)

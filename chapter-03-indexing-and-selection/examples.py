"""Chapter 3: Data Indexing and Selection
Companion to Pandas Crash Course by Shagor Rahman.
Run from this folder. Examples are sequential.
"""

# %% 00 — Setup
import pandas as pd

# %% 01 — Worked example (book p. 45)
import pandas as pd
data = {
    "Title": ["Inception", "Interstellar", "The Matrix", "The Godfather", "Parasite"],
    "Year": [2010, 2014, 1999, 1972, 2019],
    "Rating": [8.8, 8.6, 8.7, 9.2, 8.6],
    "Genre": ["Sci-Fi", "Sci-Fi", "Sci-Fi", "Crime", "Thriller"]
}
df = pd.DataFrame(data)
print(df)

# %% 02 — Method 1: Bracket Notation (The Safe Way) (book p. 46)
# Select just the Title column
titles = df["Title"]
# Check what type of object you got
print(type(titles))
# Output: <class 'pandas.core.series.Series'>
# This means: "You selected ONE column, which pandas calls a Series"
# Now let's see the actual content
print(titles)

# %% 03 — Try it yourself with another column (book p. 49)
# Select the Year column
years = df["Year"]
print(years)
# What's the average rating?
ratings = df["Rating"]
print("Average rating:", ratings.mean())

# %% 04 — Worked example (book p. 49)
# This also works for simple column names
titles = df.Title
print(titles)  # Same output as df["Title"]
# BUT WATCH OUT for these problems:
# 1. Column names with spaces won't work
# df.Movie Title  ->Syntax error
# df["Movie Title"]  ->Works fine
# 2. If a column is named "mean" or "sum" (pandas methods)
# df.mean refers to the existing mean() method
# Use df["mean"] to access the column instead

# %% 05 — Trick) (book p. 51)
# Select Title AND Rating columns together
subset = df[["Title", "Rating"]]
print(type(subset))
# Output: <class 'pandas.core.frame.DataFrame'>
# This means: "You selected multiple columns, so you still have a table (DataFrame)"
print(subset)

# %% 06 — Quick Practice: See the Difference (book p. 52)
# Run these to see what happens:
print("Single column (Series):")
print(df["Year"])
print()
print("Multiple columns (DataFrame):")
print(df[["Year", "Genre"]])
print()
print("What's the difference?")
print("Series shape:", df["Year"].shape)
print("DataFrame shape:", df[["Year"]].shape)

# %% 07 — Worked example (book p. 54)
import pandas as pd
# Our trusty movie dataset
df = pd.DataFrame({
    "Title": ["Inception", "Interstellar", "The Matrix", "The Godfather", "Parasite"],
    "Year": [2010, 2014, 1999, 1972, 2019],
    "Rating": [8.8, 8.6, 8.7, 9.2, 8.6],
    "Genre": ["Sci-Fi", "Sci-Fi", "Sci-Fi", "Crime", "Thriller"]})
print(df)

# %% 08 — Worked example (book p. 56)
# "Find the row labelled 1"
row_1 = df.loc[1]
print(row_1)

# %% 09 — Finding Specific Cells (book p. 56)
# "Find the cell at row label 1, column 'Title'"
movie_name = df.loc[1, "Title"]
print(f"The movie at label 1 is: {movie_name}")

# %% 10 — Getting Multiple Items (book p. 56)
# "Find rows labelled 0, 2, and 4, and get their Title and Genre"
favourites = df.loc[[0, 2, 4], ["Title", "Genre"]]
print(favourites)

# %% 11 — The .loc[] Slice That Surprises Everyone (book p. 57)
# In Python, list slicing is exclusive (ends BEFORE the last number)
python_list = ["A", "B", "C", "D", "E"]
print(python_list[1:3])  # ["B", "C"] only
# But in pandas .loc[], slicing is INCLUSIVE
slice_result = df.loc[1:3]  # Rows labelled 1, 2, AND 3
print(slice_result)

# %% 12 — Worked example (book p. 58)
# "Give me the first row" (position 0)
first_row = df.iloc[0]
print(first_row)

# %% 13 — Finding by Position (book p. 59)
# "Give me the cell at row position 0, column position 0"
first_cell = df.iloc[0, 0]
print(f"The very first cell is: '{first_cell}'")
# Output: The very first cell is: 'Inception'

# %% 14 — Multiple Positions (book p. 59)
# "Give me rows at positions 0 and 2, columns at positions 0 and 2"
subset = df.iloc[[0, 2], [0, 2]]
print(subset)

# %% 15 — Worked example (book p. 60)
# This works exactly like Python list slicing
slice_result = df.iloc[1:4]  # Rows at positions 1, 2, 3 (4 is excluded!)
print(slice_result)
# Compare with Python:
python_list = ["A", "B", "C", "D", "E"]
print(python_list[1:4])  # ["B", "C", "D"] - same pattern!

# %% 16 — Watch What Happens When We Change the Index (book p. 61)
# Let's give our movies meaningful labels instead of 0,1,2...
df_custom = df.copy()
df_custom.index = ["movie_A", "movie_B", "movie_C", "movie_D", "movie_E"]
print("DataFrame with custom index:")
print(df_custom)

# %% 17 — Now try this (book p. 62)
# What happens when we use .loc[] and .iloc[] differently?
print("\nUsing .loc[] with label 'movie_B':")
print(df_custom.loc["movie_B"])  # Works! Finds the label
print("\nUsing .iloc[] with position 1:")
print(df_custom.iloc[1])  # Also works! Finds position 1
print("\nTrying .loc[] with number 1 (ERROR!):")
# This will fail because there's NO integer label 1
# df_custom.loc[1]  # Uncomment to see the error

# %% 18 — Don't know? → Look at your index! (book p. 64)
# Check your index first
print("My index looks like:", df.index)
# Use .loc[] to select by label
# Use .iloc[] to select by position
# This applies regardless of the index type

# %% 19 — Worked example (book p. 65)
# Visual proof:
print(".loc[1:3] includes 3:", len(df.loc[1:3]), "rows")
print(".iloc[1:3] excludes 3:", len(df.iloc[1:3]), "rows")

# %% 20 — Rule 3: When in Doubt, Test It Out! (book p. 65)
# Create a tiny test DataFrame
test_df = pd.DataFrame({"A": [10, 20, 30, 40, 50]})
print("Test .loc[2:4]:", test_df.loc[2:4])
print("Test .iloc[2:4]:", test_df.iloc[2:4])
print("\nSee the difference? .loc gives 3 rows, .iloc gives 2!")

# %% 21 — Common Mistakes & Fixes (book p. 67)
# MISTAKE: Using .loc[] when you mean "first row"
# df.loc[0]  # Might fail if index isn't 0,1,2...
# FIX: Use .iloc[] for "first/last/third"
first_row = df.iloc[0]
# Works if the DataFrame has rows
# MISTAKE: Forgetting .loc[] includes the end
# df.loc[1:3] gives rows 1, 2, 3 (not 1, 2)
# FIX: Use .iloc[] for position-based slicing
python_style = df.iloc[1:3]
print(python_style)

# %% 22 — Quick Practice: Test Your Understanding (book p. 67)
# Given our original df with index 0,1,2,3,4:
# What will each of these give you?
print(df.loc[2])
print(df.iloc[2])
print(df.loc[1:3])
print(df.iloc[1:3])
print(df.loc[[0, 4], ["Title", "Year"]])
print(df.iloc[[0, 4], [0, 1]])

# %% 23 — Worked example (book p. 70)
# Instead of saying "Give me rows 0 and 3" (boring map coordinates)
# We say: "Show me movies where Rating > 8.7" (exciting treasure hunt!)
high_rated = df[df["Rating"] > 8.7]

# %% 24 — Worked example (book p. 71)
# Our movie dataset
df = pd.DataFrame({
    "Title": ["Inception", "Interstellar", "The Matrix", "The Godfather", "Parasite"],
    "Year": [2010, 2014, 1999, 1972, 2019],
    "Rating": [8.8, 8.6, 8.7, 9.2, 8.6],
    "Genre": ["Sci-Fi", "Sci-Fi", "Sci-Fi", "Crime", "Thriller"]
})
# Ask the question: "Is Rating > 8.7?"
mask = df["Rating"] > 8.7
print(mask)

# %% 25 — Now we use this mask to filter our DataFrame (book p. 73)
high_rated = df[mask]
# Only rows where mask is True
print(high_rated)

# %% 26 — You don't need to create the mask separately (book p. 73)
# All in one line!
high_rated = df[df["Rating"] > 8.7]
print(high_rated)

# %% 27 — Worked example (book p. 74)
# "Which movies are Sci-Fi?"
sci_fi = df[df["Genre"] == "Sci-Fi"]
# Notice: Double equals (==), not single (=)
# = means assignment (x = 5)
# == means comparison (x == 5)
print(sci_fi)

# %% 28 — Worked example (book p. 75)
# "Movies released in 2000 or later"
modern = df[df["Year"] >= 2000]
# "Movies before 2000?"
old = df[df["Year"] < 2000]
print(old)

# %% 29 — Worked example (book p. 76)
# Instead of: (df["Genre"] == "Sci-Fi") | (df["Genre"] == "Thriller")
# Use this:
selected = df[df["Genre"].isin(["Sci-Fi", "Thriller"])]
print(selected)

# %% 30 — Worked example (book p. 77)
# Intentional error example (uncomment to try):
# df["Genre"] == "Sci-Fi" & df["Year"] > 2000

# %% 31 — To get an output, run the following code (book p. 77)
# CORRECT: Parentheses around each condition
print(df[(df["Genre"] == "Sci-Fi") & (df["Year"] > 2000)])

# %% 32 — AND Conditions (Both Must Be True) (book p. 78)
# "Sci-Fi AND released after 2000"
sci_fi_recent = df[(df["Genre"] == "Sci-Fi") & (df["Year"] > 2000)]
print(sci_fi_recent)

# %% 33 — OR Conditions (Either Can Be True) (book p. 79)
# "High-rated OR Sci-Fi"
special = df[(df["Rating"] > 8.8) | (df["Genre"] == "Sci-Fi")]
print(special)

# %% 34 — NOT Conditions (Exclude These) (book p. 80)
# "Everything EXCEPT Crime"
not_crime = df[~(df["Genre"] == "Crime")]
# The ~ means "opposite"
# "Genre == Crime" is True only for The Godfather
# The Boolean mask is inverted,
# so The Godfather is excluded
print(not_crime)

# %% 35 — Let's apply everything to a realistic scenario (book p. 81)
# Netflix content library
netflix = pd.DataFrame({
    "Title": ["Stranger Things", "The Crown", "Narcos", "Money Heist", "Dark"],
    "Type": ["TV Show", "TV Show", "TV Show", "TV Show", "TV Show"],
    "Release_Year": [2016, 2016, 2015, 2017, 2017],
    "Rating": [8.7, 8.6, 8.8, 8.3, 8.8],
    "Genre": ["Drama", "Drama", "Crime", "Crime", "Sci-Fi"]
})

# %% 36 — Worked example (book p. 82)
# Step by step:
# 1. (Genre == "Crime") OR (Genre == "Sci-Fi")
#    - Crime: Narcos ✓, Money Heist ✓
#    - Sci-Fi: Dark ✓
#    - Drama: Stranger Things ✗, The Crown ✗
# 2. AND Rating > 8.5
#    - Narcos: 8.8 > 8.5 ✓→ KEEP
#    - Money Heist: 8.3 > 8.5 ✗→ SKIP
#    - Dark: 8.8 > 8.5 ✓→ KEEP
# Result: 2 shows

# %% 37 — Worked example (book p. 83)
recent_shows = netflix[netflix["Release_Year"] >= 2016]
print(recent_shows)

# %% 38 — Worked example (book p. 83)
top_crime_scifi = netflix[
    ((netflix["Genre"] == "Crime") |
     (netflix["Genre"] == "Sci-Fi")) &
    (netflix["Rating"] > 8.5)
]
print(top_crime_scifi)

# %% 39 — Worked example (book p. 83)
first_three = netflix.iloc[:3]
# Positions 0, 1, 2
# This uses .iloc[] because we want "first three" (positions)
print(first_three)

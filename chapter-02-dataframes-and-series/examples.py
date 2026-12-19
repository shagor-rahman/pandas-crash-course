"""Chapter 2: Meet the DataFrame – Your Data’s New Home
Companion to Pandas Crash Course by Shagor Rahman.
Run from this folder. Examples are sequential.
"""

# %% 00 — Setup
import pandas as pd

# %% 01 — A Simple Example (book p. 25)
import pandas as pd
prices = pd.Series([10, 12, 9, 14])
print(prices)

# %% 02 — You can optionally give a Series a name (book p. 27)
prices = pd.Series([10, 12, 9, 14], name="Price")

# %% 03 — Common) (book p. 28)
data = {
    "Name": ["Alice", "Bob", "Charlie"],
    "Age": [25, 30, 35],
    "City": ["New York", "Paris", "Tokyo"]
}
df = pd.DataFrame(data)
print(df)

# %% 04 — Worked example (book p. 30)
names = pd.Series(["Alice", "Bob", "Charlie"], name="Name")
ages = pd.Series([25, 30, 35], name="Age")
df = pd.DataFrame({"Name": names, "Age": ages})
print(df)

# %% 05 — Worked example (book p. 30)
data = [
    {"Name": "Alice", "Age": 25},
    {"Name": "Bob", "Age": 30}
]
df = pd.DataFrame(data)
print(df)

# %% 06 — Worked example (book p. 32)
movies = pd.DataFrame({
    "Title": ["Inception", "The Matrix",
              "Interstellar", "Seven",
              "Godzilla", "Anaconda"],
    "Year": [2010, 1999, 2014, 1995, 2014, 1997],
    "Rating": [8.8, 8.7, 8.6, 8.6, 6.4, 4.9]
})
print(movies)

# %% 07 — Worked example (book p. 33)
print(movies.head())

# %% 08 — Worked example (book p. 34)
print(movies.head(2))

# %% 09 — Worked example (book p. 34)
print(movies.tail())

# %% 10 — Worked example (book p. 35)
print(movies.sample(2))

# %% 11 — Worked example (book p. 36)
print(movies.shape)

# %% 12 — DataFrame's structure. (book p. 36)
movies.info()

# %% 13 — Type (book p. 38)
print(movies.describe())

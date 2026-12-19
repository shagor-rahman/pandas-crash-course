"""Chapter 4: Data Cleaning and Transformation
Companion to Pandas Crash Course by Shagor Rahman.
Run from this folder. Examples are sequential.
"""

# %% 00 — Setup
import pandas as pd

# %% 01 — Worked example (book p. 89)
# A small dataset that looks innocent but is actually dangerous
import pandas as pd
dirty_data = pd.DataFrame({
    "customer name": ["Alice", "Bob", None],
    "age": ["25", 30, "thirty-five"],
    "purchase date": ["2023-01-15", "Jan 20, 2023", None]
})
print("Our 'innocent' dataset:")
print(dirty_data)

# %% 02 — Worked example (book p. 90)
# Try to calculate average age
try:
    average_age = dirty_data["age"].mean()
    print(f"Average age: {average_age}")
except Exception as e:
    print(f"ERROR calculating average age: {type(e).__name__}")
    print("Why? '25' is text, 30 is a number, 'thirty-five' is text.")
    print("Python can't average text and numbers!")

# %% 03 — Worked example (book p. 91)
netflix_raw = pd.DataFrame({
    "movie_title": ["Inception", None, "The Matrix", "Godfather", "Parasite"],
    "yr": [2010, 2014, None, "1972", 2019],
    "rating/10": [8.8, 8.6, 8.7, 9.2, None],
    "GENRE": ["Sci-Fi", "Sci-Fi", None, "Crime", "Thriller"]})
print("The raw Netflix data you received:")
print(netflix_raw)
print("\n" + "-" * 40)
print("PROBLEMS YOU CAN SEE IMMEDIATELY:")
print("1. movie_title has None → Missing value")
print("2. '1972' is text, others are numbers → Mixed types")
print("3. rating/10 has a slash → Special character in column name")
print("4. GENRE is uppercase, others lowercase → Inconsistent")
print("5. More None values → More missing data")
print("-" * 40)

# %% 04 — Worked example (book p. 95)
# Sample dataset with missing values
movies = pd.DataFrame({
    "title": ["Inception", "Interstellar", "The Matrix", None, "Parasite"],
    "year": [2010, 2014, 1999, 1972, None],
    "rating": [8.8, 8.6, 8.7, 9.2, 8.6]})
print("Original data:")
print(movies)
# Remove rows with missing values
cleaned = movies.dropna()
print("\nAfter using dropna():")
print(cleaned)

# %% 05 — Worked example (book p. 98)
# Fill missing titles with "Unknown Title"
movies["title"] = movies["title"].fillna("Unknown Title")
print("\nAfter filling text columns:")
print(movies["title"])
# Result: None becomes "Unknown Title", others unchanged

# %% 06 — Worked example (book p. 99)
# Calculate the average year
average_year = movies["year"].mean()
print(f"\nAverage year in dataset: {average_year:.1f}")
# Fill missing years with this average
movies["year"] = movies["year"].fillna(average_year)
print("After filling numeric columns:")
print(movies["year"])

# %% 07 — Worked example (book p. 101)
values = pd.Series([10, 20, None, 30, 100])
print(values.fillna(values.median()))

# %% 08 — Replaces missing values with the previous valid value. (book p. 102)
values = pd.Series([10, None, 20, None,  30])
print(values.ffill())

# %% 09 — Replaces missing values with the next valid value. (book p. 102)
values = pd.Series([10, None, 20, None, 30])
print(values.bfill())

# %% 10 — Worked example (book p. 104)
# For movie genres, use the most common genre in the dataset
movies["genre"] = [
           "Sci-Fi", "Sci-Fi", "Sci-Fi",
           "Crime", None ]
most_common_genre = movies["genre"].mode()[0]
print(f"Most common genre: {most_common_genre}")
movies["genre"] = movies["genre"].fillna(
                     most_common_genre)
print(movies["genre"])

# %% 11 — Worked example (book p. 108)
confusing_df = pd.DataFrame({
    "Cust Name": ["Alice", "Bob"],
    "Age (years)": [25, 30],
    "Sale$": [100.50, 200.75]
})
print("Before renaming the columns:")
print(confusing_df)
# Rename the columns
clean_df = confusing_df.rename(columns={
    "Cust Name": "customer_name",
    "Age (years)": "age_years",
    "Sale$": "sale_amount_usd"})
print("\nAfter renaming the columns:")
print(clean_df)

# %% 12 — Consider the following example (book p. 111)
text_value = "25"
number_value = 30
# Intentional TypeError (uncomment to try):
# text_value + number_value

# %% 13 — This is one of the most common data issues. (book p. 111)
years = pd.Series(["2010", "2014", "1999", "1972"])

# %% 14 — Fix: Convert text to numbers (book p. 111)
years = years.astype(int)

# %% 15 — Worked example (book p. 112)
dates = pd.Series(["2023-01-15", "2023-02-20"])

# %% 16 — Fix: Convert to datetime (book p. 112)
dates = pd.to_datetime(dates)

# %% 17 — Worked example (book p. 112)
dirty_values = pd.Series(["10", "20", "thirty", "40"])

# %% 18 — Safe conversion using to_numeric() (book p. 113)
clean_values = pd.to_numeric(dirty_values, errors="coerce")

# %% 19 — Practice 1: Numbers Stored as Text (book p. 113)
years = pd.Series(["2010", "2014", "1999", "1972"])
years = years.astype(int)
print(years.mean())

# %% 20 — Practice 2: Dates Stored as Text (book p. 114)
dates = pd.Series(["2023-01-15", "2023-02-20", "2023-03-10"])
dates = pd.to_datetime(dates)
print(dates[1] - dates[0])

# %% 21 — Worked example (book p. 114)
dates = pd.Series([
    "2023-01-15",
    "2023-02-20",
    "2023-03-10",
    "March 5, 2023"])
dates = pd.to_datetime(dates, format="mixed")
print(dates)

# %% 22 — Practice 3: Dirty Data with Mixed Types (book p. 114)
dirty_series = pd.Series(["10", "20", "thirty", "40", "N/A", "50.5"])
clean_series = pd.to_numeric(dirty_series, errors="coerce")
print(clean_series)

# %% 23 — Consider the following example (book p. 116)
movies = pd.DataFrame({
     "title": ["Inception", "Interstellar", "Inception"],
   "rating": [8.8, 8.6, 8.8]})
print(movies.duplicated())

# %% 24 — Remove duplicate rows (book p. 117)
movies = movies.drop_duplicates()
print(movies)

# %% 25 — Worked example (book p. 117)
genres = pd.Series([ " Sci-Fi ",
                     "SCI-FI",
                     "sci-fi",
                     " Crime "])
clean_genres = genres.str.strip().str.lower()
print(clean_genres)

# %% 26 — Worked example (book p. 119)
# Sample dataset
movies = pd.DataFrame({
    "title": ["Inception", "Interstellar", "The Matrix", "Parasite", "Godfather"],
    "rating": [8.8, 8.6, 8.7, 9.2, 9.2],
    "num_reviews": [1500, 1200, 1300, 900, 1000]
})
# Create a "popularity score" that balances rating and number of reviews
movies["popularity_score"] = movies["rating"] * (movies["num_reviews"] / 1000)
# Check results
print(movies[["title", "rating", "num_reviews", "popularity_score"]])

# %% 27 — Worked example (book p. 121)
# Sample dataset
movies = pd.DataFrame({
    "title": ["Inception", "Interstellar", "The Matrix", "Parasite", "Godfather"],
    "genre": ["Sci-Fi", "Sci-Fi", "Sci-Fi", "Thriller", "Crime"]
})
# Define mapping from genre text to numbers
genre_to_code = {
    "Sci-Fi": 1,
    "Crime": 2,
    "Thriller": 3,
    "Drama": 4,
    "Comedy": 5
}
# Apply mapping
movies["genre_code"] = movies["genre"].map(genre_to_code)
# Check results
print(movies[["title", "genre", "genre_code"]])

# %% 28 — Worked example (book p. 123)
# Sample dataset
movies = pd.DataFrame({
    "title": ["Inception", "Interstellar", "The Matrix", "Parasite", "Godfather"],
    "rating": [8.8, 8.6, 8.7, 8.5, 9.2]
})
# Define a custom function to categorise movies
def categorise_movie(rating):
    if rating >= 9.0:
        return "Masterpiece"
    elif rating >= 8.5:
        return "Excellent"
    elif rating >= 8.0:
        return "Good"
    else:
        return "Average"
# Apply the function to each rating
movies["quality_tier"] = movies["rating"].apply(categorise_movie)
# Check results
print(movies[["rating", "quality_tier"]])

# %% 29 — Worked example (book p. 125)
import pandas as pd
# Sample Netflix dataset with missing values and mixed types
netflix_raw = pd.DataFrame({
    "movie_title": ["Inception", "Interstellar", None, "Parasite", "The Matrix"],
    "yr": ["2010", "2014", "1972", None, "1999"],
    "rating/10": [8.8, 8.6, 9.2, None, 8.7],
    "GENRE": ["Sci-Fi", "Sci-Fi", "Drama", "Thriller", None]
})
print(netflix_raw)

# %% 30 — Always start by understanding your data (book p. 126)
print("Dataset dimensions:")
print(netflix_raw.shape)
print("\nData types:")
print(netflix_raw.dtypes)
print("\nMissing values:")
print(netflix_raw.isnull().sum())
print("\nFirst five rows:")
print(netflix_raw.head())

# %% 31 — Worked example (book p. 128)
netflix_clean = netflix_raw.copy()
netflix_clean["movie_title"] = netflix_clean["movie_title"].fillna("Unknown Title")

# %% 32 — Year column (yr) – numeric values stored as text (book p. 129)
netflix_clean["yr"] = pd.to_numeric(
    netflix_clean["yr"], errors="coerce")
median_year = netflix_clean["yr"].median()
median_year = round(median_year)
netflix_clean["yr"] = netflix_clean["yr"].fillna(median_year)

# %% 33 — Worked example (book p. 129)
mean_rating = netflix_clean["rating/10"].mean()
netflix_clean["rating/10"] = netflix_clean["rating/10"].fillna(mean_rating )

# %% 34 — Worked example (book p. 129)
most_common_genre = netflix_clean["GENRE"].mode()[0]
netflix_clean["GENRE"] = netflix_clean["GENRE"].fillna(most_common_genre)

# %% 35 — Worked example (book p. 130)
print(netflix_clean)

# %% 36 — Worked example (book p. 130)
netflix_clean = netflix_clean.rename(columns={
    "movie_title": "title",
    "yr": "release_year",
    "rating/10": "rating",
    "GENRE": "genre"})
print(netflix_clean)

# %% 37 — Step 3: Ensure Correct Data Types (book p. 131)
netflix_clean["release_year"] = netflix_clean["release_year"].astype(int)
print(netflix_clean)

# %% 38 — Create a new feature era based on release_year (book p. 132)
def era_from_year(year):
    if year >= 2000:
        return "2000 or Later"
    elif year >= 1990:
        return "1990s"
    else:
        return "Classic"
netflix_clean["era"] = (
    netflix_clean["release_year"]
    .apply(era_from_year))
print(netflix_clean)

# %% 39 — Step 5: Quick Quality Check (book p. 133)
netflix_clean.info()  # Check data types and missing values
print(netflix_clean.head())

# %% 40 — Check this (book p. 134)
print(netflix_clean.isnull().sum())

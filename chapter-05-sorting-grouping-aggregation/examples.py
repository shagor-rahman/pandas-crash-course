"""Chapter 5: Sorting, Grouping and Aggregation
Companion to Pandas Crash Course by Shagor Rahman.
Run from this folder. Examples are sequential.
"""

# %% 00 — Setup
import pandas as pd

# %% 01 — Worked example (book p. 144)
import pandas as pd
# Our cleaned, analysis-ready Netflix-style dataset
movies = pd.DataFrame({
    "title": ["Inception", "Interstellar", "The Matrix", "The Godfather", "Parasite", "Joker", "Avengers: Endgame", "Toy Story", "Pulp Fiction", "The Lion King"],
    "release_year": [2010, 2014, 1999, 1972, 2019, 2019, 2019, 1995, 1994, 1994],
    "rating": [8.8, 8.6, 8.7, 9.2, 8.6, 8.5, 8.4, 8.3, 8.9, 8.5],
    "num_reviews": [2000, 1500, 2500, 3000, 1800, 1600, 2200, 1200, 2100, 1400],
    "genre": ["Sci-Fi", "Sci-Fi", "Sci-Fi", "Crime", "Thriller", "Crime", "Action", "Animation", "Crime", "Animation"]
})
print("Our clean, analysis-ready dataset:")
print(movies.head())
print(f"\nDataset shape: {movies.shape}")
print(f"Genres: {movies['genre'].unique()}")
print(f"Years range: {movies['release_year'].min()} to {movies['release_year'].max()}")

# %% 02 — Worked example (book p. 148)
# Sort movies by rating, highest first
top_movies = movies.sort_values(by="rating", ascending=False)
print("Movies sorted by rating (highest first):")
print(top_movies[["title", "rating", "genre"]])

# %% 03 — Worked example (book p. 150)
movies_sorted = movies.sort_values(
    by=["rating", "num_reviews"],
    ascending=[False, False]
)
print("Movies sorted by rating, then by number of reviews:")
print(movies_sorted[["title", "rating", "num_reviews"]])

# %% 04 — Worked example (book p. 152)
# Business question: "What's the average rating for each genre?"
# Step 1: Group by genre
# Step 2: Calculate average rating for each group
genre_ratings = movies.groupby("genre")["rating"].mean()
print("Average rating by genre:")
print(genre_ratings)

# %% 05 — Python code to implement these (book p. 154)
# Business question: "Give me a complete summary for each genre"
genre_summary = movies.groupby("genre").agg({
    "rating": "mean",           # Average rating
    "num_reviews": "sum",       # Total reviews
    "title": "count"            # Number of movies
})
# Clean up the column names
genre_summary = genre_summary.rename(columns={
    "title": "num_movies",      # "count" of titles = number of movies
    "rating": "avg_rating",     # "mean" of rating = average rating
    "num_reviews": "total_reviews"  # "sum" of reviews = total reviews
})
print("Complete genre summary:")
print(genre_summary)

# %% 06 — Worked example (book p. 158)
rating_stats = movies["rating"].agg(["count", "mean", "min", "max", "std"])
print("Rating statistics across all movies:")
print(rating_stats)

# %% 07 — Worked example (book p. 159)
# Business question: "For each genre, show me multiple statistics about reviews"
review_stats = movies.groupby("genre")["num_reviews"].agg([
    "count",    # How many movies in this genre?
    "mean",     # Average reviews per movie
    "sum",     # Total reviews across all movies in genre
    "min",      # Least-reviewed movie in genre
    "max"      # Most-reviewed movie in genre
])
print("Review statistics by genre:")
print(review_stats)

# %% 08 — DataFrame. (book p. 161)
# Before groupby: regular DataFrame
print("Type before groupby:", type(movies))
# After groupby: the genre column becomes the index
grouped = movies.groupby("genre")["rating"].mean()
print("Type after groupby:", type(grouped))
print("\nNotice: 'genre' is now the index, not a regular column")
print(grouped)

# %% 09 — The Solution: .reset_index() (book p. 162)
# Convert the index back to a regular column
grouped_reset = grouped.reset_index()
print("After reset_index():")
print(grouped_reset)
print(f"\nNow 'genre' is a regular column again")
print(f"You can access it with: grouped_reset['genre']")

# %% 10 — Pro tip: Chain it directly (book p. 164)
# Do grouping and reset in one line
result = movies.groupby("genre")["rating"].mean().reset_index()

# %% 11 — Worked example (book p. 164)
# Sort by rating (highest first), then by number of reviews
featured_movies = movies.sort_values(
    by=["rating", "num_reviews"],
    ascending=[False, False]
).head(5)  # Only show top 5
print("Movies to feature on homepage (top-rated, most-reviewed):")
print(featured_movies[["title", "rating", "num_reviews", "genre"]])

# %% 12 — Worked example (book p. 165)
# Group by genre, calculate multiple metrics
genre_performance = movies.groupby("genre").agg({
    "rating": "mean",
    "num_reviews": ["sum", "mean"],
    "title": "count"
}).round(2)  # Round to 2 decimal places
genre_performance.columns = ["avg_rating", "total_reviews", "avg_reviews_per_movie", "num_movies"]
genre_performance = genre_performance.sort_values("avg_rating", ascending=False)
print("Genre performance (sorted by average rating):")
print(genre_performance)

# %% 13 — Worked example (book p. 167)
# Create decade column first
movies["decade"] = (movies["release_year"]
// 10) * 10
# Group by decade
decade_summary = movies.groupby("decade").agg({
    "title": "count",
    "rating": "mean",
    "num_reviews": "sum"
}).rename(columns={"title": "movies_count"}).reset_index()
print("Content summary by release decade:")
print(decade_summary.sort_values("decade"))

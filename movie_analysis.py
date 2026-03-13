import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
data = pd.read_csv("movie_metadata.csv")

# Display first 5 rows
print("First 5 rows of dataset:")
print(data.head())

# Dataset info
print("\nDataset Information:")
print(data.info())

# Average IMDB rating
avg_rating = data["imdb_score"].mean()
print("\nAverage IMDB Rating:", avg_rating)

# Top 10 highest rated movies
top_movies = data.sort_values(by="imdb_score", ascending=False).head(10)

print("\nTop 10 Highest Rated Movies:")
print(top_movies[["movie_title", "imdb_score"]])

# Rating distribution
plt.figure(figsize=(8,5))
sns.histplot(data["imdb_score"], bins=20)

plt.title("IMDB Rating Distribution")
plt.xlabel("Rating")
plt.ylabel("Number of Movies")

plt.show()

# Movies released per year
movies_per_year = data["title_year"].value_counts().sort_index()

plt.figure(figsize=(10,5))
movies_per_year.plot(kind="line")

plt.title("Movies Released Per Year")
plt.xlabel("Year")
plt.ylabel("Number of Movies")

plt.show()

# Top directors
top_directors = data["director_name"].value_counts().head(10)

plt.figure(figsize=(8,5))
top_directors.plot(kind="bar")

plt.title("Top 10 Directors")
plt.xlabel("Director")
plt.ylabel("Number of Movies")

plt.show()
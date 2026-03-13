import streamlit as st
import pandas as pd
import plotly.express as px

# Page configuration
st.set_page_config(page_title="Movie Rating Dashboard", layout="wide")

# Title
st.title("🎬 Movie Rating Analysis Dashboard")

# Load dataset
data = pd.read_csv("movie_metadata.csv")

# Remove rows with missing year
data = data.dropna(subset=["title_year"])

# -------------------------------
# Natural Language Search
# -------------------------------

st.subheader("🔎 Natural Language Movie Search")

query = st.text_input(
    "Ask something like: 'rating above 8', 'movies after 2010', 'director nolan', 'avatar'"
)

if query:
    q = query.lower()

    if "rating above" in q:
        value = float(q.split("rating above")[1])
        result = data[data["imdb_score"] > value]

    elif "after" in q:
        year = int(q.split("after")[1])
        result = data[data["title_year"] > year]

    elif "director" in q:
        name = q.split("director")[1].strip()
        result = data[data["director_name"].str.contains(name, case=False, na=False)]

    else:
        result = data[data["movie_title"].str.contains(q, case=False, na=False)]

    st.write("### Search Results")
    st.dataframe(result[["movie_title","director_name","imdb_score","title_year"]])

st.divider()

# -------------------------------
# Sidebar Filters
# -------------------------------

st.sidebar.header("Filters")

year_range = st.sidebar.slider(
    "Select Year Range",
    int(data["title_year"].min()),
    int(data["title_year"].max()),
    (2000, 2016)
)

rating_filter = st.sidebar.slider(
    "Minimum IMDB Rating",
    float(data["imdb_score"].min()),
    float(data["imdb_score"].max()),
    5.0
)

# Apply filters
filtered_data = data[
    (data["title_year"] >= year_range[0]) &
    (data["title_year"] <= year_range[1]) &
    (data["imdb_score"] >= rating_filter)
]

# -------------------------------
# KPI Cards
# -------------------------------

col1, col2, col3 = st.columns(3)

col1.metric("Total Movies", len(filtered_data))
col2.metric("Average Rating", round(filtered_data["imdb_score"].mean(),2))
col3.metric("Highest Rating", filtered_data["imdb_score"].max())

st.divider()

# -------------------------------
# Top Movies Table
# -------------------------------

st.subheader("🏆 Top 10 Highest Rated Movies")

top_movies = filtered_data.sort_values(
    by="imdb_score",
    ascending=False
).head(10)

st.dataframe(top_movies[["movie_title","director_name","imdb_score"]])

st.divider()

# -------------------------------
# Charts
# -------------------------------

col1, col2 = st.columns(2)

# Rating distribution
fig1 = px.histogram(
    filtered_data,
    x="imdb_score",
    nbins=20,
    title="IMDB Rating Distribution"
)

col1.plotly_chart(fig1, use_container_width=True)

# Movies per year
movies_year = filtered_data["title_year"].value_counts().sort_index().reset_index()
movies_year.columns = ["Year", "Movies"]

fig2 = px.line(
    movies_year,
    x="Year",
    y="Movies",
    title="Movies Released Per Year"
)

col2.plotly_chart(fig2, use_container_width=True)

st.divider()

# -------------------------------
# Genre Pie Chart
# -------------------------------

st.subheader("🎭 Top Genres")

genre_counts = filtered_data["genres"].value_counts().head(10).reset_index()
genre_counts.columns = ["Genre","Count"]

fig3 = px.pie(
    genre_counts,
    names="Genre",
    values="Count",
    title="Top Movie Genres"
)

st.plotly_chart(fig3, use_container_width=True)
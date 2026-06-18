import pandas as pd

# Load the raw dataset
df = pd.read_csv("netflix_titles.csv")

# Explore before cleaning
print(df.columns)
print(df.info())

# Handle missing values - fill rather than drop to preserve data
df["director"] = df["director"].fillna("Unknown")
df["cast"] = df["cast"].fillna("Unknown")
df["country"] = df["country"].fillna("Unknown")
df["date_added"] = df["date_added"].fillna("Unknown")
df["rating"] = df["rating"].fillna("Unknown")
df["duration"] = df["duration"].fillna("Unknown")

# Investigate Kenya-related titles
kenya = df[df["country"].str.contains("Kenya")]
print(kenya[["title", "country"]])
print(len(kenya))

# Most common rating
print(df["rating"].value_counts())

# Top genres - split multi-value column then explode to count individually
genres = df["listed_in"].str.split(", ").explode()
print(genres.value_counts().head(10))

# Save cleaned dataset
df.to_csv("netflix_clean.csv", index=False)
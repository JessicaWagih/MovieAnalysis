# --- Import Libraries ---
# install in terminal: python -m pip install kagglehub pandas numpy matplotlib
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os
import kagglehub

# Import using Kaggle API
path = kagglehub.dataset_download("tmdb/tmdb-movie-metadata")
print("Path to dataset files:", path)

print(os.listdir(path)) # list file names in the dataset directory

# --- Load csv file in folder and load it ---
df = pd.read_csv(os.path.join(path, "tmdb_5000_movies.csv"))

# --- Display DataFrame Information ---
print(df.shape) # size of df
print(df.head()) # first 5 rows
print(df.columns.tolist()) # column names
print(df.dtypes) # column & data types
print(df.isna().sum()) # missing values
print((df["budget"] == 0).sum(), "movies with budget = 0")
print((df["revenue"] == 0).sum(), "movies with revenue = 0")

# --- Data Cleaning ---

# Keeping relevant columns
df= df[["title", "budget", "revenue", "release_date", "runtime", "vote_average", "popularity"]].copy() 

# Remove duplicate movies
df =df.drop_duplicates(subset="title")

# Remove movies with budget/revenue with invalid values 
df = df[(df["budget"] > 0) & (df["revenue"] > 0)]

# converts release_date to datetime format & drop NA values
df= df.dropna(subset=["release_date"])
df["year"]= pd.to_datetime(df["release_date"]).dt.year

# new column for profit and return on investment (ROI)
df["profit"]= df["revenue"] - df["budget"]
df["roi"]= df["profit"] / df["budget"]

# --- Save cleaned data to csv file ---
df.to_csv("cleaned_movies.csv", index=False)



# MovieAnalysis
# Do Expensive Movies Actually Make More Money?

CSC245 data science project
Team Members: Abigail Vincent & Jessica Mellika

## Overview
This project analyzes whether movies with higher budgets earn more revenue, and whether they earn a better return per dollar spent.

## Questions Analyzed 
1. Do movies with higher budgets earn more revenue?
2. Do expensive movies earn better return on investment?

## Data
- ** Source: ** TMDB 5000 Movie Dataset on Kaggle (https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata )
- ** Raw size: ** 4,803 movies, 20 fields
- ** After Cleaning: ** 3,228 movies, 10 fields (movies_clean.csv)
- **Fields Used: ** title, release_date, budget, revenue, runtime, vote_average, popularity
- **Fields created: ** year, profit ( revenue-budget), roi (profit/budget)
- ** Time span: ** films up to about 2016

## Cleaning steps
1. Kept relvant columns
2. Removed duplicate titles
3. Removed movies with budget or revenue of 0 
4. Removed rows with missing release date
5. Normalized the release year and calculated profit and ROI

## Tools
Python 3 in VS Code, with pandas, numpy, matplotlib, and kagglehub

## Charts
- **Scatter plot (budget vs revenue)**
- **Bar Graph (most revenue per dollar from different tiers)

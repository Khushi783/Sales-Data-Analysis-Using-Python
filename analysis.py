import pandas as pd

# Load dataset with correct encoding
df = pd.read_csv("data/superstore.csv", encoding="latin1")

# Display first 5 rows
print(df.head())

print("\n--- Dataset Information ---")

# Total rows and columns
print("Dataset Shape:", df.shape)

# All column names
print("\nColumn Names:")
print(df.columns.tolist())

# Dataset information
print("\nDataset Info:")
df.info()

# Statistical summary
print("\nStatistical Summary:")
print(df.describe())

print("\n--- Missing Values ---")

print(df.isnull().sum())

print("\n--- Duplicate Records ---")

print("Total Duplicates:", df.duplicated().sum())

print("\n--- Unique Values ---")

print("Unique Orders:", df["Order ID"].nunique())
print("Unique Customers:", df["Customer ID"].nunique())
print("Unique Products:", df["Product ID"].nunique())

print("\n--- Data Cleaning ---")

# Convert date columns
df["Order Date"] = pd.to_datetime(
    df["Order Date"],
    format="%m/%d/%Y"
)

df["Ship Date"] = pd.to_datetime(
    df["Ship Date"],
    format="%m/%d/%Y"
)

# Check updated data types
print("\nUpdated Data Types:")
print(df.dtypes)

# Check dataset shape
print("\nFinal Dataset Shape:", df.shape)

print("\nData Cleaning Completed Successfully!")

print("\n========== SALES ANALYSIS ==========")

# Total Sales
total_sales = df["Sales"].sum()
print("Total Sales:", round(total_sales, 2))

# Total Profit
total_profit = df["Profit"].sum()
print("Total Profit:", round(total_profit, 2))

# Total Quantity Sold
total_quantity = df["Quantity"].sum()
print("Total Quantity Sold:", total_quantity)

# Average Sales
average_sales = df["Sales"].mean()
print("Average Sales:", round(average_sales, 2))

# Sales by Category
print("\n--- Sales by Category ---")
print(df.groupby("Category")["Sales"].sum().sort_values(ascending=False))

# Profit by Category
print("\n--- Profit by Category ---")
print(df.groupby("Category")["Profit"].sum().sort_values(ascending=False))

# Sales by Region
print("\n--- Sales by Region ---")
print(df.groupby("Region")["Sales"].sum().sort_values(ascending=False))

import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create folder for graphs
os.makedirs("images", exist_ok=True)

sns.set_theme(style="whitegrid")

# 1. Sales by Category
plt.figure(figsize=(8, 5))

category_sales = df.groupby("Category")["Sales"].sum().sort_values(ascending=False)

sns.barplot(x=category_sales.index, y=category_sales.values)

plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("images/sales_by_category.png")
plt.close()


# 2. Profit by Category
plt.figure(figsize=(8, 5))

category_profit = df.groupby("Category")["Profit"].sum().sort_values(ascending=False)

sns.barplot(x=category_profit.index, y=category_profit.values)

plt.title("Profit by Category")
plt.xlabel("Category")
plt.ylabel("Total Profit")
plt.tight_layout()
plt.savefig("images/profit_by_category.png")
plt.close()


# 3. Sales by Region
plt.figure(figsize=(8, 5))

region_sales = df.groupby("Region")["Sales"].sum().sort_values(ascending=False)

sns.barplot(x=region_sales.index, y=region_sales.values)

plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("images/sales_by_region.png")
plt.close()

print("\nAll Graphs Generated Successfully!")

# Monthly Sales Analysis

print("\n--- Monthly Sales Analysis ---")

# Extract year and month
df["Year-Month"] = df["Order Date"].dt.to_period("M")

# Calculate monthly sales
monthly_sales = df.groupby("Year-Month")["Sales"].sum()

print("\nMonthly Sales:")
print(monthly_sales)

# Find highest sales month
best_month = monthly_sales.idxmax()
best_sales = monthly_sales.max()

print("\nBest Sales Month:", best_month)
print("Highest Monthly Sales:", round(best_sales, 2))

# Create monthly sales graph
plt.figure(figsize=(12, 6))

monthly_sales.index = monthly_sales.index.astype(str)

sns.lineplot(
    x=monthly_sales.index,
    y=monthly_sales.values,
    marker="o"
)

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(rotation=90)
plt.tight_layout()

plt.savefig("images/monthly_sales_trend.png")
plt.close()

print("\nMonthly Sales Graph Generated Successfully!")

print("\n--- Top 10 Best-Selling Products ---")

top_products = (
    df.groupby("Product Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print(top_products)

# Create graph
plt.figure(figsize=(12, 7))

sns.barplot(
    x=top_products.values,
    y=top_products.index
)

plt.title("Top 10 Best-Selling Products")
plt.xlabel("Total Sales")
plt.ylabel("Product Name")
plt.tight_layout()

plt.savefig("images/top_10_products.png")
plt.close()

print("\nTop Products Graph Generated Successfully!")
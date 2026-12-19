# Name: Sagar Kumar
# Roll Number: RU-25-11239
# Unit: 5
# Question Number: 5.1

import pandas as pd
import numpy as np
import os

# Get current file location
script_folder = os.path.dirname(os.path.abspath(__file__))

# Create sales dataset
data = {
    "Transaction_ID": range(101, 121),

    "Product": [
        "Laptop", "Mouse", "Keyboard", "Monitor",
        "Laptop", "Mouse", "Keyboard", "Monitor",
        "Laptop", "Mouse", "Keyboard", "Monitor",
        "Laptop", "Mouse", "Keyboard", "Monitor",
        "Laptop", "Mouse", "Keyboard", "Monitor"
    ],

    "Category": [
        "Electronics", "Accessories", "Accessories",
        "Electronics", "Electronics", "Accessories",
        "Accessories", "Electronics", "Electronics",
        "Accessories", "Accessories", "Electronics",
        "Electronics", "Accessories", "Accessories",
        "Electronics", "Electronics", "Accessories",
        "Accessories", "Electronics"
    ],

    "Quantity": [
        2, 5, 3, 1, 1, 4, 2, 2, 3, 6,
        2, 1, np.nan, 3, 4, 2, 1, 5, 3, 2
    ],

    "Price": [
        45000, 500, 1200, 8000, 45000,
        500, 1200, 8000, 45000, 500,
        1200, 8000, 45000, np.nan, 1200,
        8000, 45000, 500, 1200, 8000
    ]
}


# Create DataFrame
df = pd.DataFrame(data)

# Insert duplicate record
df = pd.concat(
    [df, df.iloc[[0]]],
    ignore_index=True
)

print("\n===== ORIGINAL DATASET =====")
print(df)

# Check missing values
print("\n===== MISSING VALUES =====")
print(df.isnull().sum())

# Check duplicate records
print("\nDuplicate Records:", df.duplicated().sum())

# Remove duplicate records
df = df.drop_duplicates()

print("\n===== AFTER REMOVING DUPLICATES =====")
print(df)

# Fill missing numerical values using median
df["Quantity"] = df["Quantity"].fillna(
    df["Quantity"].median()
)

df["Price"] = df["Price"].fillna(
    df["Price"].median()
)

# Fill missing categorical values using mode
df["Product"] = df["Product"].fillna(
    df["Product"].mode()[0]
)

# Calculate total sales
df["Total_Sales"] = df["Quantity"] * df["Price"]

print("\n===== CLEANED DATASET =====")
print(df)

# Series arithmetic
print("\n===== SERIES ARITHMETIC =====")

quantity_series = df["Quantity"]
price_series = df["Price"]

sales_series = quantity_series * price_series

print("Sales Series:")
print(sales_series)

# Series alignment
print("\n===== SERIES ALIGNMENT =====")

series1 = pd.Series(
    [100, 200, 300],
    index=["A", "B", "C"]
)

series2 = pd.Series(
    [50, 100, 150],
    index=["B", "C", "D"]
)

print("Series 1:")
print(series1)

print("\nSeries 2:")
print(series2)

print("\nAddition:")
print(series1 + series2)

# Using loc
print("\n===== LOC EXAMPLE =====")

print(df.loc[0:4, ["Product", "Quantity", "Total_Sales"]])

# Using iloc
print("\n===== ILOC EXAMPLE =====")

print(df.iloc[0:5, 0:4])

# GroupBy aggregation
print("\n===== CATEGORY-WISE SALES =====")

category_report = df.groupby("Category").agg(
    Total_Sales=("Total_Sales", "sum"),
    Average_Sales=("Total_Sales", "mean"),
    Total_Transactions=("Transaction_ID", "count")
)

print(category_report)

# Product-wise aggregation
print("\n===== PRODUCT-WISE SALES =====")

product_report = df.groupby("Product").agg(
    Total_Quantity=("Quantity", "sum"),
    Total_Revenue=("Total_Sales", "sum")
)

print(product_report)

# Statistical description
print("\n===== STATISTICAL DESCRIPTION =====")

print(df.describe())

# Save cleaned dataset inside Unit_5
csv_file = os.path.join(script_folder, "cleaned_sales.csv")

df.to_csv(csv_file, index=False)

print("\nCleaned dataset saved successfully!")
print("File location:", csv_file)

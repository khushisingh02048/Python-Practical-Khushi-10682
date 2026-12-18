 
# Question 5.1: Sales Data Cleaning & Aggregation

import pandas as pd
import numpy as np

# Step 1: Create Sales DataFrame
data = {
    "Order_ID": [101, 102, 103, 104, 105, 106, 107, 108,
                 109, 110, 111, 112, 113, 114, 115, 101, 102],

    "Date": ["2026-12-01", "2026-12-02", "2026-12-03",
             "2026-12-04", "2026-12-05", "2026-12-06",
             "2026-12-07", "2026-12-08", "2026-12-09",
             "2026-12-10", "2026-12-11", "2026-12-12",
             "2026-12-13", "2026-12-14", "2026-12-15",
             "2026-12-01", "2026-12-02"],

    "Region": ["North", "South", "East", "West", "North",
               "South", "East", "West", "North", "South",
               "East", "West", np.nan, "South", "North",
               "North", "South"],

    "Category": ["Electronics", "Clothing", "Food", "Electronics",
                 "Clothing", "Food", "Electronics", "Clothing",
                 "Food", "Electronics", "Clothing", "Food",
                 "Electronics", "Clothing", "Food",
                 "Electronics", "Clothing"],

    "Product": ["Laptop", "Shirt", "Rice", "Mobile", "Jeans",
                "Wheat", "Tablet", "Shoes", "Sugar", "Laptop",
                "Jacket", "Rice", "Mobile", "Shirt", np.nan,
                "Laptop", "Shirt"],

    "Units_Sold": [2, 5, 10, 3, np.nan, 8, 4, 6, 12,
                   2, 5, 10, 3, 7, 9, 2, 5],

    "Unit_Price": [50000, 800, 60, np.nan, 1200, 50,
                   15000, 2000, 45, 50000, 2500, 60,
                   15000, 800, 45, 50000, 800]
}

df = pd.DataFrame(data)

print("----- ORIGINAL DATA -----")
print(df)

# Step 2: Remove Duplicate Rows
df = df.drop_duplicates()

print("\n----- AFTER REMOVING DUPLICATES -----")
print(df)

# Step 3: Handle Missing Values
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])

df["Product"] = df["Product"].fillna(df["Product"].mode()[0])

df["Units_Sold"] = df["Units_Sold"].fillna(
    df["Units_Sold"].median()
)

df["Unit_Price"] = df["Unit_Price"].fillna(
    df["Unit_Price"].median()
)

print("\n----- CLEANED DATA -----")
print(df)

# Step 4: Calculate Total Sales using Series
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

print("\n----- TOTAL SALES -----")
print(df[["Order_ID", "Product", "Total_Sales"]])

# Step 5: Series Arithmetic and Alignment
units = df.set_index("Order_ID")["Units_Sold"]
prices = df.set_index("Order_ID")["Unit_Price"]

aligned_sales = units * prices

print("\n----- SERIES ALIGNMENT -----")
print(aligned_sales)

# Step 6: Filtering using loc
print("\n----- LOC FILTER (NORTH REGION) -----")
print(df.loc[df["Region"] == "North"])

# Step 7: Filtering using iloc
print("\n----- ILOC FILTER (FIRST FIVE ROWS) -----")
print(df.iloc[0:5])

# Step 8: GroupBy Region
print("\n----- REGION-WISE SALES SUMMARY -----")

region_summary = df.groupby("Region").agg(
    Total_Units=("Units_Sold", "sum"),
    Average_Units=("Units_Sold", "mean"),
    Total_Sales=("Total_Sales", "sum"),
    Order_Count=("Order_ID", "count")
)

print(region_summary)

# Step 9: GroupBy Category
print("\n----- CATEGORY-WISE SALES SUMMARY -----")

category_summary = df.groupby("Category").agg(
    Total_Units=("Units_Sold", "sum"),
    Average_Units=("Units_Sold", "mean"),
    Total_Sales=("Total_Sales", "sum"),
    Order_Count=("Order_ID", "count")
)

print(category_summary)

# Step 10: Describe Statistics
print("\n----- DESCRIPTIVE STATISTICS -----")
print(df.describe())

print("\nSales Data Analysis Completed Successfully!")

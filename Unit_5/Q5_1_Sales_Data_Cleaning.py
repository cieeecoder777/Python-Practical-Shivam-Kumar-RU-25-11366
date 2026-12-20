# Name: Shivam Kumar
# Roll Number: RU-25-11366
# Unit: 5
# Question Number: 5.1

import pandas as pd
import numpy as np

data = [
    [1001, "2026-01-01", "East", "Food", "Rice", 5, 50],
    [1002, "2026-01-02", "West", "Tech", "Mouse", 3, 400],
    [1003, "2026-01-03", "East", "Clothing", "Shirt", 2, 700],
    [1004, "2026-01-04", "North", "Food", "Oil", 4, 150],
    [1005, "2026-01-05", "South", "Tech", "Keyboard", 2, 900],
    [1006, "2026-01-06", "West", "Food", "Wheat", 6, 40],
    [1007, "2026-01-07", "North", "Clothing", "Jeans", 2, 1000],
    [1008, "2026-01-08", "South", "Tech", "Cable", 5, 100],
    [1009, "2026-01-09", "East", "Food", "Tea", 3, 200],
    [1010, "2026-01-10", "West", "Clothing", "Shoes", 1, 1200],
    [1011, "2026-01-11", "North", "Tech", "USB", 4, 250],
    [1012, "2026-01-12", "South", "Food", "Sugar", 8, 45],
    [1013, "2026-01-13", "East", "Tech", "Monitor", 1, 6000],
    [1014, "2026-01-14", "West", "Food",  "Flour", 5, 55],
    [1015, "2026-01-15", "North", "Clothing", "Cap", 3, 300],
    [1015, "2026-01-15", "North", "Clothing", "Cap", 3, 300],
    [1014, "2026-01-14", "West", "Food", "Flour", 5, 55],
]
df = pd.DataFrame(data, columns=["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"])
df.loc[2, "Units_Sold"] = np.nan
df.loc[5, "Region"] = np.nan
df.loc[8, "Unit_Price"] = np.nan

df = df.drop_duplicates()
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

print("Cleaned data:\n", df)
print("\nUsing loc:\n", df.loc[df["Total_Sales"] > 500, ["Order_ID", "Total_Sales"]])
print("\nUsing iloc:\n", df.iloc[:5])
print("\nRegion summary:\n", df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nCategory summary:\n", df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nDescription:\n", df.describe())
df.to_csv("cleaned_sales.csv", index=False)
print("Saved cleaned_sales.csv")

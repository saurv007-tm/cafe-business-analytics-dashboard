
import pandas as pd

# Load cafe sales data
df = pd.read_csv("data/sales.csv")

# 1. Display first 5 records
print("\n--- FIRST 5 RECORDS ---")
print(df.head())

# 2. Dataset size
print("\n--- DATASET SIZE ---")
print("Rows and Columns:", df.shape)

# 3. Column names
print("\n--- COLUMN NAMES ---")
print(df.columns.tolist())

# 4. Data types
print("\n--- DATA TYPES ---")
print(df.dtypes)

# 5. Check missing values
print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

# 6. Statistical summary
print("\n--- STATISTICAL SUMMARY ---")
print(df.describe())

#calculate revenue for each order
df["Revenue"] = df["Quantity"]*df["Unit_Price"]-df["Discount"]
print(df["Revenue"])

#calculate Total Revenue
total_revenue = df["Revenue"].sum()

# Total orders
total_order = df["Order_ID"].nunique()

#total Quantity sold
total_quantity = df["Quantity"].sum()

#Avearge order value
AOV = total_revenue/total_order

#=======CAFE BUSSINESS REPORT========
print("Total Revenue :",total_revenue)
print("Total Orders :",total_order)
print("Total Item sold :",total_quantity)
print("Average Order Value :",AOV)

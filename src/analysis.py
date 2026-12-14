import pandas as pd
import matplotlib.pyplot as plt

#Reading data from csv
df = pd.read_csv("data/sales.csv")
print(df)

#create Revenue column
df["Revenue"] = df["Quantity"]*df["Unit_Price"]-df["Discount"]

#grouping quantity of same products
product_sales = df.groupby("Product")["Quantity"].sum()
print(product_sales)

#grouping Revenue of same products
product_revenue = df.groupby("Product")["Revenue"].sum()
print(product_revenue)

#grouping Revenue of same category
cate = df.groupby("Category")["Revenue"].sum()
print(cate)

#======Daily Sales Trend======
daily_revenue = df.groupby("Date")["Revenue"].sum()
print(daily_revenue)

best_sales_date = daily_revenue.idxmax()
highest_daily_revenue = daily_revenue.max()
print("Best sales date :",best_sales_date)
print("Highest Daily Revenue :",highest_daily_revenue)

#======Payment mode======
payment_orders = df.groupby("Payment_Mode")["Order_ID"].nunique()
print(payment_orders)

#======Revenue from payment Mode======
payment_revenue = df.groupby("Payment_Mode")["Revenue"].sum()
print(payment_revenue)

#======Popular Mode======
popular_payment = payment_orders.idxmax()
print("Most popular Payment Mode :",popular_payment)

#======check for missing values======
missing_values = df.isnull().sum()
print(missing_values)

#======check for Duplicates value======
duplicates = df.duplicated().sum()
print("Duplicate Rows:", duplicates)

duplicate_orders = df["Order_ID"].duplicated().sum()
print("Duplicate Orders:", duplicate_orders)

#======Revenue v/s Product bar chart======
plt.bar(product_revenue.index, product_revenue.values)
plt.xlabel("Product")
plt.ylabel("Revenue")
plt.title("Revenue v/s product")

plt.show()

#====Daily Revenue Chart====
plt.plot(daily_revenue.index, daily_revenue.values,marker = 'o')
plt.xlabel("Dates")
plt.ylabel("Revenue")
plt.title("Daily sales report")
plt.xticks(rotation=45)
plt.grid(True)

plt.show()

#====payment mode distribution====
plt.pie(payment_orders.values,labels =payment_orders.index,autopct='%1.1f%%',startangle=90)
plt.title("Payment Mode Distribution")
plt.show()

#calculations
total_revenue = df["Revenue"].sum()
total_order = df["Order_ID"].nunique()
total_quantity = df["Quantity"].sum()
AOV = total_revenue / total_order
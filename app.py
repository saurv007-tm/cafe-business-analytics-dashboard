import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import src.analysis as analysis


st.set_page_config(page_title="Cafe Business Dashboard", layout="wide")
st.title(" ☕Cafe Sales Analytics Dashboard")
st.caption("Business Performance & Sales Insight")
st.write("Welcome to the Cafe Sales Analysis Dashboard")
st.divider()
st.subheader("📊 Business Overview")

st.header("Sales Filters")

df = analysis.df.copy()

df["Date"] = pd.to_datetime(df["Date"]).dt.date

start_date, end_date = st.sidebar.date_input(
    "Select Date Range",
    value=(df["Date"].min(), df["Date"].max())
)

selected_products = st.sidebar.multiselect(
    "Select Products",
    options=df["Product"].unique(),
    default=df["Product"].unique()
)
selected_payment = st.sidebar.multiselect(
    "Select Payment Mode",
    options=df["Payment_Mode"].unique(),
    default=df["Payment_Mode"].unique()
)

st.sidebar.header("Dashboard Filters")
filtered_df = df[
    (df["Date"] >= start_date) &
    (df["Date"] <= end_date)
]
filtered_df = filtered_df[
    filtered_df["Product"].isin(selected_products)
]
filtered_df = filtered_df[
    filtered_df["Payment_Mode"].isin(selected_payment)
]

product_revenue = filtered_df.groupby("Product")["Revenue"].sum()
daily_revenue = filtered_df.groupby("Date")["Revenue"].sum()
best_product = product_revenue.idxmax() if not product_revenue.empty else "No data"
best_product_revenue = product_revenue.max() if not product_revenue.empty else 0
best_sales_date = daily_revenue.idxmax() if not daily_revenue.empty else "No data"
highest_daily_revenue = daily_revenue.max() if not daily_revenue.empty else 0
payment_orders = filtered_df.groupby("Payment_Mode")["Order_ID"].nunique()

total_revenue = filtered_df["Revenue"].sum()
total_orders = filtered_df["Order_ID"].nunique()
total_quantity = filtered_df["Quantity"].sum()

AOV = total_revenue / total_orders if total_orders > 0 else 0

col1, col2, col3, col4 = st.columns(4)


col1.metric("Total Revenue", f"₹{total_revenue:,.2f}")
col2.metric("Total Orders", total_orders)
col3.metric("Items Sold", total_quantity)
col4.metric("Average Order Value", f"₹{AOV:,.2f}")

#charts
#product revenue chart
st.header("Product Performance")

fig, ax = plt.subplots(figsize=(10, 4))

ax.bar(
    product_revenue.index,
    product_revenue.values
)

ax.set_xlabel("Product")
ax.set_ylabel("Revenue (₹)")
ax.yaxis.set_major_formatter(
    plt.FuncFormatter(lambda x, pos: f"₹{x:,.0f}")
)
ax.set_title("Revenue by Product")

st.pyplot(fig, use_container_width=True)
st.divider()

#daily revenue trend
st.header("Daily Revenue Trend")

fig, ax = plt.subplots(figsize=(10, 4))

ax.plot(
    daily_revenue.index,
    daily_revenue.values,
    marker="o"
)

ax.set_xlabel("Date")
ax.set_ylabel("Revenue (₹)")
ax.yaxis.set_major_formatter(
    plt.FuncFormatter(lambda x, pos: f"₹{x:,.0f}")
)
fig.autofmt_xdate()
ax.set_title("Daily Revenue Trend")

plt.xticks(rotation=45)
ax.grid(True, linestyle="--", alpha=0.5)

st.pyplot(fig, use_container_width=True)
st.divider()

#payment mode distribution
st.header("Payment Mode Distribution")

fig, ax = plt.subplots(figsize=(10, 4))

ax.pie(
    payment_orders.values,
    labels=payment_orders.index,
    autopct='%1.1f%%',
    startangle=90
)

ax.set_title("Orders by Payment Mode")

st.pyplot(fig, use_container_width=True)
st.divider()

st.divider()
st.header("💡 Business Insights")

insight1, insight2 = st.columns(2)

insight1.metric(
    "Best-selling Product",
    best_product
)

insight2.metric(
    "Highest Revenue Day",
    str(best_sales_date)
)

st.divider()
st.header("📋 Product Performance Details")

product_summary = filtered_df.groupby("Product").agg(
    Total_Quantity=("Quantity", "sum"),
    Total_Revenue=("Revenue", "sum")
)

st.dataframe(product_summary, use_container_width=True)


st.divider()
st.header("📥 Download Sales Report")

csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Sales Report",
    data=csv,
    file_name="cafe_sales_report.csv",
    mime="text/csv"
)
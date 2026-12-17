import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("ecommerce_sales_dataset.csv", parse_dates=["Order_Date"])

print(df.info())
print(df.isna().sum())
print("Duplicate rows:", df.duplicated().sum())

total_revenue = df["Revenue"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order_ID"].nunique()
total_customers = df["Customer_ID"].nunique()
aov = total_revenue / total_orders

print("Revenue:", total_revenue)
print("Profit:", total_profit)
print("Orders:", total_orders)
print("Customers:", total_customers)
print("Average Order Value:", aov)

monthly = df.groupby(df["Order_Date"].dt.to_period("M").astype(str))["Revenue"].sum()
monthly.plot(kind="line", marker="o", figsize=(10,5), title="Monthly Revenue Trend")
plt.xticks(rotation=60); plt.tight_layout(); plt.show()

category = df.groupby("Category")["Revenue"].sum().sort_values(ascending=False)
category.plot(kind="bar", figsize=(8,5), title="Revenue by Category")
plt.ylabel("Revenue"); plt.tight_layout(); plt.show()

region = df.groupby("Region")["Revenue"].sum().sort_values(ascending=False)
region.plot(kind="bar", figsize=(8,5), title="Revenue by Region")
plt.ylabel("Revenue"); plt.tight_layout(); plt.show()

first_order = df.groupby("Customer_ID")["Order_Date"].transform("min")
df["Customer_Type"] = df["Order_Date"].eq(first_order).map({True:"New", False:"Repeat"})

customer = df.groupby("Customer_ID").agg(
    Orders=("Order_ID","nunique"),
    Revenue=("Revenue","sum"),
    Profit=("Profit","sum")
).reset_index()
customer["AOV"] = customer["Revenue"] / customer["Orders"]
print(customer.sort_values("Revenue", ascending=False).head(10))

product = df.groupby(["Product","Category"]).agg(
    Revenue=("Revenue","sum"),
    Profit=("Profit","sum"),
    Orders=("Order_ID","nunique")
).reset_index().sort_values("Revenue", ascending=False)
print(product.head(10))

monthly.reset_index().to_csv("monthly_kpis.csv", index=False)
category.reset_index(name="Revenue").to_csv("category_kpis.csv", index=False)
region.reset_index(name="Revenue").to_csv("region_kpis.csv", index=False)
customer.sort_values("Revenue", ascending=False).to_csv("customer_kpis.csv", index=False)
product.to_csv("product_kpis.csv", index=False)

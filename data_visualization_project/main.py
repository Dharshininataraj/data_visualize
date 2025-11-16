import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("data/superstore_sales.csv")
df["OrderDate"] = pd.to_datetime(df["OrderDate"])

# ------------------------
# 1. Sales by Category
# ------------------------
category_sales = df.groupby("Category")["Sales"].sum()

plt.figure(figsize=(8,5))
category_sales.plot(kind="bar")
plt.title("Total Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("output/sales_by_category.png")
plt.close()

# ------------------------
# 2. Sales by Region
# ------------------------
region_sales = df.groupby("Region")["Sales"].sum()

plt.figure(figsize=(8,5))
region_sales.plot(kind="bar")
plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("output/sales_by_region.png")
plt.close()

# ------------------------
# 3. Monthly Sales Trend
# ------------------------
monthly_sales = df.resample("M", on="OrderDate")["Sales"].sum()

plt.figure(figsize=(8,5))
monthly_sales.plot(kind="line", marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("output/monthly_sales_trend.png")
plt.close()

# ------------------------
# 4. Top Customers
# ------------------------
top_customers = df.groupby("CustomerName")["Sales"].sum().sort_values(ascending=False).head(5)

plt.figure(figsize=(8,5))
top_customers.plot(kind="bar")
plt.title("Top 5 Customers by Sales")
plt.xlabel("Customer Name")
plt.ylabel("Total Spend")
plt.tight_layout()
plt.savefig("output/top_customers.png")
plt.close()

print("All charts created successfully!")

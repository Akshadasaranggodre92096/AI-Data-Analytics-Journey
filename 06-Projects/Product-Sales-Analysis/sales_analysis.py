
import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
data = pd.read_csv("sales_data.csv")

# Dataset Information
print("\nDataset Information:")
data.info()

print("\nFirst 5 Records:")
print(data.head())

# Basic Sales Analysis
print("\nTotal Sales:", data["Sales"].sum())
print("Average Sales:", data["Sales"].mean())
print("Highest Sales:", data["Sales"].max())
print("Lowest Sales:", data["Sales"].min())

# Category-wise Sales
category_sales = data.groupby("Category")["Sales"].sum()
print("\nCategory-wise Sales:")
print(category_sales)

# Category-wise Product Count
category_count = data.groupby("Category")["Product"].count()
print("\nCategory-wise Product Count:")
print(category_count)

# Region-wise Sales
region_sales = data.groupby("Region")["Sales"].sum()
print("\nRegion-wise Sales:")
print(region_sales)

# Region-wise Average Sales
region_average = data.groupby("Region")["Sales"].mean()
print("\nRegion-wise Average Sales:")
print(region_average)

# Category-wise Bar Chart
category_sales.plot(kind="bar")
plt.title("Category-wise Sales")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

# Region-wise Bar Chart
region_sales.plot(kind="bar")
plt.title("Region-wise Sales")
plt.xlabel("Region")
plt.ylabel("Total Sales")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

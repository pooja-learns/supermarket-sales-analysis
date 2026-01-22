import pandas as pd
import matplotlib.pyplot as plt

# 1. Read the sales file
df = pd.read_csv("SuperMarket Analysis.csv")

# 2. Show first 5 rows
print("FIRST 5 ROWS:")
print(df.head())

# 3. Show column names
print("\nCOLUMNS IN THE DATA:")
print(df.columns)

# 4. Total sales (sum of 'Sales' column)
total_sales = df["Sales"].sum()
print("\nTOTAL SALES (all branches):", total_sales)

# 5. Total sales by branch
sales_by_branch = df.groupby("Branch")["Sales"].sum()
print("\nSALES BY BRANCH:")
print(sales_by_branch)

# 6. Average rating
avg_rating = df["Rating"].mean()
print("\nAVERAGE CUSTOMER RATING:", avg_rating)

# 7. Bar chart: Sales by Branch
branches = sales_by_branch.index
values = sales_by_branch.values

plt.bar(branches, values, color=["red", "green", "blue"])
plt.title("Sales by Branch")
plt.xlabel("Branch")
plt.ylabel("Total Sales")
plt.show()

# 8. Save branch sales summary to a new CSV file
summary_df = sales_by_branch.reset_index()
summary_df.columns = ["Branch", "Total_Sales"]

summary_df.to_csv("branch_sales_summary.csv", index=False)
print("\nSaved branch sales summary to branch_sales_summary.csv")

# 9. Sales by product line
sales_by_product = df.groupby("Product line")["Sales"].sum().sort_values(ascending=False)
print("\nSALES BY PRODUCT LINE:")
print(sales_by_product)

# 10. Bar chart: Sales by Product Line
plt.figure()  # start a new figure
plt.barh(sales_by_product.index, sales_by_product.values, color="purple")
plt.title("Sales by Product Line")
plt.xlabel("Total Sales")
plt.ylabel("Product Line")
plt.tight_layout()
plt.show()



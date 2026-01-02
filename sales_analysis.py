import pandas as pd

# Load dataset
df = pd.read_csv("sales_data.csv")

# Display first few rows
print("Dataset Preview:")
print(df.head())

# Check basic information
print("\nDataset Info:")
print(df.info())

# Handle missing values
df.fillna(0, inplace=True)

# Calculate metrics
total_revenue = df["Total_Sales"].sum()
average_sales = df["Total_Sales"].mean()
max_sale = df["Total_Sales"].max()

# Best selling product
best_product = df.groupby("Product")["Total_Sales"].sum().idxmax()

# Display results
print("\n--- Sales Analysis Report ---")
print(f"Total Revenue: ₹{total_revenue}")
print(f"Average Sale Value: ₹{average_sales}")
print(f"Highest Single Sale: ₹{max_sale}")
print(f"Best Selling Product: {best_product}")

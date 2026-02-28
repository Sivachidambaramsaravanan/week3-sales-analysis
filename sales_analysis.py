# Step 1: Import pandas library
import pandas as pd

# Step 2: Load CSV file
df = pd.read_csv("sales_data.csv")

print("🔹 First 5 rows of data:")
print(df.head())

# Step 3: Check dataset information
print("\n🔹 Dataset Info:")
print(df.info())

# Step 4: Handle missing values
# Fill missing Quantity and Price with 0
df['Quantity'] = df['Quantity'].fillna(0)
df['Price'] = df['Price'].fillna(0)

# Recalculate Total_Sales where missing
df['Total_Sales'] = df['Quantity'] * df['Price']

# Step 5: Remove duplicate rows
df = df.drop_duplicates()

# Step 6: Analysis
total_sales = df['Total_Sales'].sum()
average_sales = df['Total_Sales'].mean()
max_sale = df['Total_Sales'].max()
min_sale = df['Total_Sales'].min()

# Best selling product
best_product = df.groupby('Product')['Total_Sales'].sum().idxmax()

# Step 7: Print results
print("\n📊 Sales Analysis Results")
print(f"Total Sales: ₹{total_sales}")
print(f"Average Sale: ₹{average_sales}")
print(f"Highest Sale: ₹{max_sale}")
print(f"Lowest Sale: ₹{min_sale}")
print(f"Best Selling Product: {best_product}")
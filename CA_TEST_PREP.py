# Step 1: Load and Inspect

# 1. Import necessary libraries: pandas for data handling, matplotlib for plotting
import pandas as pd
import matplotlib as plot

# 2. Load the CSV dataset into a pandas DataFrame
df = pd.read_csv('retail_sales_za_2024_2025.csv')

# Print basic structure and data types of the DataFrame
print("LOADING THE DATASET \n")
print(df.info())

# 3. Display the first 15 rows of the dataset
print("FIRST 15 ROWS: \n")
print(df.head(15))

# 4. Show the number of rows and columns, and summary statistics for numeric columns
print("DATASHAPE: \n")
print(df.shape)
print("DATA STATISTICS: \n")
print(df.describe())


# Step 2: Clean the Data

# 5. Rename the column 'customer type' to 'CustomerType' for easier access
print("RENAMING A COLUMN : \n")
print(df.rename(columns={'customer type': 'CustomerType'}))

# NOTE: The above rename only shows the result but doesn't change the original DataFrame. 
# Use inplace=True if you want to make it permanent:
# df.rename(columns={'customer type': 'CustomerType'}, inplace=True)

# 6. Count missing (NaN) values in each column
print("Missing values per column: \n")
print(df.isnull().sum())

# 7. Replace missing values in the 'Region' column with the string 'Unknown'
print("Replace missing values in the `Region` column with 'Unknown'. \n")
print(df['Region'].fillna('Unknown', inplace=True))  # Changes applied directly
print(df.head(15))  # Display updated rows


# Step 3: Create New Columns

print("NEW COLUMNS: \n")

# Convert 'OrderDate' column to datetime format (important for date-based operations)
df['OrderDate'] = pd.to_datetime(df['OrderDate'])

# Extract Year and Month from 'OrderDate' and store in new columns
df['Year'] = df['OrderDate'].dt.year
df['Month'] = df['OrderDate'].dt.month

# Show the new columns
print(df[['OrderDate', 'Year', 'Month']])

# 9. Add a new column 'GrossRevenue' calculated as UnitPrice × Quantity
print("GROSS REVENUE: \n ")
df['GrossRevenue'] = df['UnitPrice'] * df['Quantity']
print(df[['UnitPrice', 'Quantity', 'GrossRevenue']])

# 10. Add 'ProfitMargin' as Profit / Sales
# Handle potential divide-by-zero by letting pandas automatically assign NaN if Sales = 0
print("PROFIT MARGIN: \n")
df['ProfitMargin'] = df['Profit'] / df['Sales']
print(df[['Profit', 'Sales', 'ProfitMargin']])


# Step 4: Sorting and Filtering

# 11. Show the top 10 rows with the highest sales values
print("TOP 10 SALES ")
top_10_sales = df.sort_values(by='Sales', ascending=False).head(10)
print(top_10_sales)

# 12. Filter all rows where profit is less than 0 (loss-making orders)
print("LOSS SALES \n")
loss_sales = df[df['Profit'] < 0].head(15)
print(loss_sales)

# 13. Show top 10 orders by ProfitMargin where Quantity is 5 or more
# FIXED: Use >= 5 instead of <= 5
print("TOP 10 ORDERS")
top_10_orders = df[df['Quantity'] >= 5].sort_values(by='ProfitMargin', ascending=True).head(10)
print(top_10_orders)


# Step 5: Aggregation

# 14. Calculate total Sales and total Profit for each Region
total_sales_byRegion = df.groupby('Region', as_index=False)[['Sales', 'Profit']].sum()
print(total_sales_byRegion)

# 15. Calculate average Discount and average ProfitMargin by Category
average = df.groupby('Category', as_index=False)[['Discount', 'ProfitMargin']].mean()
print("Calculate average Discount and ProfitMargin by Category. \n")
print(average)

# 16. Show monthly sales trend for the year 2025

# Filter the DataFrame to only include orders from the year 2025
df_2025 = df[df['OrderDate'].dt.year == 2025]

# Group the 2025 data by month and sum the Sales values
monthly_sales_2025 = df_2025.groupby(df_2025['OrderDate'].dt.month)['Sales'].sum().reset_index()

# Rename columns to make the result more readable
monthly_sales_2025.columns = ['Month', 'TotalSales']

# Ensure the results are sorted by Month
monthly_sales_2025 = monthly_sales_2025.sort_values(by='Month')

# Display monthly total sales for 2025
print(monthly_sales_2025)

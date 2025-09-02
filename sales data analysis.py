import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from statsmodels.tsa.seasonal import seasonal_decompose

# Load the Excel dataset
data = pd.read_excel(r"C:\Users\admin\Downloads\Product-Sales-Region.xlsx")

# Basic data check
print(data.head())
print(data.info())

# Handle missing values if any
data = data.dropna()

# Convert 'Date' column to datetime format
data['Date'] = pd.to_datetime(data['Date'])

# Create 'Month' period if not already in correct format
data['Month'] = data['Date'].dt.to_period('M')

# Aggregate sales by month using 'TotalPrice'
monthly_sales = data.groupby('Month')['TotalPrice'].sum().reset_index()
monthly_sales['Month'] = monthly_sales['Month'].dt.to_timestamp()

# Plot monthly total sales trend
plt.figure(figsize=(12, 6))
sns.lineplot(x='Month', y='TotalPrice', data=monthly_sales)
plt.title('Monthly Sales Trend')
plt.xlabel('Month')
plt.ylabel('Total Sales')
plt.show()

# Product-wise total sales
product_sales = data.groupby('Product')['TotalPrice'].sum().sort_values(ascending=False).reset_index()

# Plot product sales performance
plt.figure(figsize=(12, 6))
sns.barplot(x='TotalPrice', y='Product', data=product_sales)
plt.title('Product Sales Performance')
plt.xlabel('Total Sales')
plt.ylabel('Product')
plt.show()

# Decompose the monthly sales time series
monthly_sales.set_index('Month', inplace=True)
result = seasonal_decompose(monthly_sales['TotalPrice'], model='additive', period=12)
result.plot()
plt.show()

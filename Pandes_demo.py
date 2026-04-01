import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sqlalchemy import column
import matplotlib
matplotlib.use('TkAgg')
plt.show(block=True)
# Create a sample DataFrame
data=pd.read_excel(r"c:\Users\karth\Downloads\Power BI Training Files (2) (1)\Power BI Training Files\01B-Daily Products Sales profit.xlsx")
# Display the first few rows of the DataFrame
print(data.head())
# Display summary statistics of the DataFrame
print(data.describe())
# Check for missing values
print(data.isnull().sum())
# max value in the DataFrame
print(data.max())

print(data[data['Profit'] == data['Profit'].max()])
 #Group the data by 'Product' and calculate the total profit for each product
profit_by_product = data.groupby('Product')['Profit'].sum().reset_index()
# Sort the products by total profit in descending order
profit_by_product = profit_by_product.sort_values('Profit', ascending=False)    
 #Create a bar plot to visualize the total profit by product


# Clean column names
data.columns = data.columns.str.strip()

# Check columns
print(data.columns)

# Use correct column name
profit_by_product = data.groupby('Product')['Profit'].sum().reset_index()
print(data.pivot_table(index='Product', values='Profit', aggfunc='sum').sort_values(by='Profit', ascending=False))
data['age']=data['age'].astype(str)
print(data.dtypes)
data['age'] = data['age'].str.replace(' years', '').astype(int)
print(data.dtypes)
data['sales'] = data['sales'].fillna(data['sales'].mean())
print(data.isnull().sum())
print(data.loc[10, 'sales'])
print(data.loc[10,['age']>30,'sales'])

print(data.iloc[10, 3])
print(data.iloc[0],data.iloc[0, 3])



# Create a bar plot to visualize the total profit by product

plt.figure(figsize=(10, 6)) 
sns.barplot(x='Product', y='Profit', data=profit_by_product, palette='viridis')
plt.title('Total Profit by Product')
plt.xlabel('Product')
plt.ylabel('Total Profit')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

#line chart
plt.figure(figsize=(10, 6))
sns.lineplot(x='Date', y='Profit', data=data, marker='o')
plt.title('Profit Over Time')
plt.xlabel('Date')
plt.ylabel('Profit')
plt.show()

#barchart
plt.figure(figsize=(10, 6))
sns.barplot(x='Product', y='Profit', data=data, palette='viridis')
plt.title('Profit by Product')
plt.xlabel('Product')
plt.ylabel('Profit')
plt.show()

#pie chart
profit_by_product = data.groupby('Product')['Profit'].sum()
plt.figure(figsize=(8, 8))
plt.pie(profit_by_product, labels=profit_by_product.index, autopct='%1.1f%%', startangle=140)
plt.title('Profit Distribution by Product')
plt.axis('equal')
plt.show()

#scatter plot
plt.figure(figsize=(10, 6))
sns.scatterplot(x='Sales', y='Profit', data=data, hue='Product', palette='viridis')
plt.title('Sales vs Profit')
plt.xlabel('Sales')
plt.ylabel('Profit')
plt.show()

#histogram
plt.figure(figsize=(10, 6))
sns.histplot(data['Profit'], bins=20, kde=True, color='blue')
plt.title('Distribution of Profit')
plt.xlabel('Profit')
plt.ylabel('Frequency')
plt.show()

#numpy visulation
# Create a sample array
arr = np.random.rand(100)
# Create a histogram of the array
plt.figure(figsize=(10, 6))
plt.hist(arr, bins=20, color='green', alpha=0.7)
plt.title('Histogram of Random Values')
plt.xlabel('Value')
plt.ylabel('Frequency')
plt.show()


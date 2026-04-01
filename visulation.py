import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
sns.set_style("whitegrid")
plt.figure(figsize=(10,5))

# Load data
df = pd.read_excel(r"c:\Users\karth\Downloads\Power BI Training Files (2) (1)\Power BI Training Files\01B-Daily Products Sales profit.xlsx")
print(df.head())
# Split Product & Category
df[['Product', 'Category']] = df['Product; Category'].str.split(';', expand=True)
df['Category'] = df['Category'].str.strip()

# -------------------------------
# 1. Bar Chart (Sales by Category)
# -------------------------------
plt.figure()
df.groupby('Category')['Sales'].sum().plot(kind='bar')
plt.title("Sales by Category")
plt.show()

# -------------------------------
# 2. Pie Chart (Category Share)
# -------------------------------
plt.figure()
df.groupby('Category')['Sales'].sum().plot(kind='pie', autopct='%1.1f%%')
plt.title("Sales Share by Category")
plt.ylabel("")
plt.show()

# -------------------------------
# 3. Histogram (Sales)
# -------------------------------
plt.figure()
plt.hist(df['Sales'])
plt.title("Sales Distribution")
plt.show()

# -------------------------------
# 4. Histogram (Profit)
# -------------------------------
plt.figure()
plt.hist(df['profit'])
plt.title("Profit Distribution")
plt.show()

# -------------------------------
# 5. Scatter Plot (Sales vs Profit)
# -------------------------------
plt.figure()
plt.scatter(df['Sales'], df['profit'])
plt.title("Sales vs Profit")
plt.xlabel("Sales")
plt.ylabel("Profit")
plt.show()

# -------------------------------
# 6. Line Chart (Sales Trend)
# -------------------------------
plt.figure()
plt.plot(df.index, df['Sales'], marker='o')
plt.title("Sales Trend")
plt.show()

# -------------------------------
# 7. Line Chart (Profit Trend)
# -------------------------------
plt.figure()
plt.plot(df.index, df['profit'], marker='o')
plt.title("Profit Trend")
plt.show()

# -------------------------------
# 8. Bar Chart (Top Products)
# -------------------------------
plt.figure()
df.groupby('Product')['Sales'].sum().sort_values(ascending=False).head(5).plot(kind='bar')
plt.title("Top 5 Products")
plt.show()

# -------------------------------
# 9. Scatter (Cost vs Profit)
# -------------------------------
plt.figure()
plt.scatter(df['Cost'], df['profit'])
plt.title("Cost vs Profit")
plt.xlabel("Cost")
plt.ylabel("Profit")
plt.show()

# -------------------------------
# 10. Box Plot (Profit Spread)
# -------------------------------
plt.figure()
plt.boxplot(df['profit'])
plt.title("Profit Boxplot")
plt.show()

# -------------------------------
# 11. Category Count
# -------------------------------
plt.figure()
df['Category'].value_counts().plot(kind='bar')
plt.title("Category Count")
plt.show()


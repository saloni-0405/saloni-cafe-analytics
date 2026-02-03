import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

# ============================
# Load Dataset
# ============================
df = pd.read_csv("data/cafe_sales.csv")

print("\n--- Dataset Preview ---")
print(df.head())

print("\n--- Dataset Shape ---")
print(df.shape)

print("\n--- Dataset Info ---")
print(df.info())

# ============================
# Feature Engineering
# ============================
df['date'] = pd.to_datetime(df['date'])
df['total_sales'] = df['price'] * df['quantity']
df['year'] = df['date'].dt.year
df['month'] = df['date'].dt.month

# ============================
# NumPy-Based Statistical EDA
# ============================
print("\n--- Statistical Summary (NumPy) ---")

avg_order_value = np.mean(df['total_sales'])
median_order_value = np.median(df['total_sales'])
std_dev_sales = np.std(df['total_sales'])
max_sale = np.max(df['total_sales'])
min_sale = np.min(df['total_sales'])

print(f"Average Order Value: ₹{avg_order_value:.2f}")
print(f"Median Order Value: ₹{median_order_value:.2f}")
print(f"Sales Std Deviation: ₹{std_dev_sales:.2f}")
print(f"Max Sale Value: ₹{max_sale}")
print(f"Min Sale Value: ₹{min_sale}")

# ============================
# Seaborn Visual EDA
# ============================

# 1️⃣ Distribution of Total Sales
plt.figure(figsize=(8, 5))
sns.histplot(df['total_sales'], kde=True, bins=20, color='#8e5a2a')
plt.title("Distribution of Total Sales")
plt.xlabel("Total Sales (₹)")
plt.ylabel("Frequency")
plt.show()

# 2️⃣ Category-wise Sales Distribution (Outlier Detection)
plt.figure(figsize=(6, 4))
sns.boxplot(x='category', y='total_sales', data=df, palette='Set2')
plt.title("Category-wise Sales Distribution")
plt.xlabel("Category")
plt.ylabel("Total Sales (₹)")
plt.show()

# 3️⃣ Time Slot vs Sales
plt.figure(figsize=(6, 4))
sns.barplot(x='time_slot', y='total_sales', data=df, estimator=np.sum)
plt.title("Total Sales by Time Slot")
plt.xlabel("Time Slot")
plt.ylabel("Total Revenue (₹)")
plt.show()

# 4️⃣ Order Type Comparison
plt.figure(figsize=(6, 4))
sns.barplot(x='order_type', y='total_sales', data=df, estimator=np.sum)
plt.title("Dine-in vs Takeaway Revenue")
plt.xlabel("Order Type")
plt.ylabel("Total Revenue (₹)")
plt.show()

# ============================
# Pandas EDA (Comparative)
# ============================
print("\n--- Category-wise Revenue ---")
print(df.groupby('category')['total_sales'].sum())

print("\n--- Order Type Revenue ---")
print(df.groupby('order_type')['total_sales'].sum())

print("\n--- Payment Mode Usage ---")
print(df['payment_mode'].value_counts())

print("\nEDA Completed Successfully.")

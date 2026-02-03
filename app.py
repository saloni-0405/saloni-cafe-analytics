from flask import Flask, render_template
import pandas as pd

app = Flask(__name__)

# Load dataset
df = pd.read_csv("data/cafe_sales.csv")

# Feature engineering
df['date'] = pd.to_datetime(df['date'])
df['total_sales'] = df['price'] * df['quantity']

# ======================
# KPIs (EDA Core)
# ======================
total_revenue = int(df['total_sales'].sum())
total_orders = len(df)
best_item = df.groupby('item')['quantity'].sum().idxmax()
top_payment = df['payment_mode'].value_counts().idxmax()

# ======================
# Aggregations (EDA)
# ======================
category_sales = df.groupby('category')['total_sales'].sum().to_dict()
time_sales = df.groupby('time_slot')['total_sales'].sum().to_dict()

# Daily sales trend
daily_sales = (
    df.groupby('date')['total_sales']
    .sum()
    .reset_index()
)
daily_sales['date'] = daily_sales['date'].astype(str)
daily_sales = daily_sales.to_dict(orient='records')

# Monthly sales trend (EDA level-up)
monthly_sales = (
    df.groupby(df['date'].dt.to_period('M'))['total_sales']
    .sum()
    .reset_index()
)
monthly_sales['date'] = monthly_sales['date'].astype(str)
monthly_sales = monthly_sales.to_dict(orient='records')

# ======================
# Routes
# ======================
@app.route("/")
def dashboard():
    return render_template(
        "dashboard.html",
        total_revenue=total_revenue,
        total_orders=total_orders,
        best_item=best_item,
        top_payment=top_payment,
        category_sales=category_sales,
        time_sales=time_sales,
        daily_sales=daily_sales,
        monthly_sales=monthly_sales
    )

if __name__ == "__main__":
    app.run(debug=True)

import pandas as pd
import random
from datetime import datetime, timedelta

random.seed(42)

items = [
    ("Coffee", "Beverage", 80),
    ("Tea", "Beverage", 40),
    ("Cold Coffee", "Beverage", 120),
    ("Sandwich", "Snack", 120),
    ("Burger", "Snack", 150),
    ("Pastry", "Snack", 90),
    ("Samosa", "Snack", 30),
]

time_slots = ["Morning", "Afternoon", "Evening"]
payment_modes = ["UPI", "Cash", "Card"]
order_types = ["Dine-in", "Takeaway"]

start_date = datetime(2024, 1, 1)
end_date = datetime(2025, 6, 30)

records = []

for _ in range(150):
    item, category, price = random.choice(items)
    date = start_date + timedelta(
        days=random.randint(0, (end_date - start_date).days)
    )

    records.append({
        "date": date.strftime("%Y-%m-%d"),
        "time_slot": random.choice(time_slots),
        "item": item,
        "category": category,
        "price": price,
        "quantity": random.randint(1, 6),
        "payment_mode": random.choice(payment_modes),
        "order_type": random.choice(order_types)
    })

df = pd.DataFrame(records)
df.to_csv("data/cafe_sales.csv", index=False)

print("✅ Dataset generated: data/cafe_sales.csv")
print("Rows:", len(df))

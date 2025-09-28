# scripts/seed_data.py
import random, csv, os
from datetime import datetime, timedelta

os.makedirs("data", exist_ok=True)

NUM_PRODUCTS = 200
NUM_RETAILERS = 80
NUM_ORDERS = 2000
categories = ["Grocery","Beverages","Snacks","Household","Personal Care","Electronics"]
brands = ["BrandA","BrandB","BrandC","LocalX","LocalY"]

# products.csv
with open("data/products.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["product_id","name","category","brand","description","price","tags"])
    for i in range(1, NUM_PRODUCTS+1):
        cat = random.choice(categories)
        brand = random.choice(brands)
        name = f"{cat[:3].upper()} Prod {i}"
        desc = f"{name} by {brand}. Good for {cat.lower()} needs."
        tags = f"{cat},{brand}"
        price = round(random.uniform(10,500),2)
        writer.writerow([f"P{i}", name, cat, brand, desc, price, tags])

# retailers.csv
with open("data/retailers.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["retailer_id","name","location"])
    for i in range(1, NUM_RETAILERS+1):
        writer.writerow([f"R{i}", f"Retailer_{i}", f"City_{random.randint(1,20)}"])

# orders.csv (order-level: retailer, product, qty, date)
start = datetime.now() - timedelta(days=365)
with open("data/orders.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["order_id","retailer_id","product_id","quantity","order_date"])
    for oid in range(1, NUM_ORDERS+1):
        rid = f"R{random.randint(1,NUM_RETAILERS)}"
        pid = f"P{random.randint(1,NUM_PRODUCTS)}"
        qty = random.randint(1,10)
        date = start + timedelta(days=random.randint(0,364))
        writer.writerow([f"O{oid}", rid, pid, qty, date.strftime("%Y-%m-%d")])

print("Seed data created in data/*.csv")

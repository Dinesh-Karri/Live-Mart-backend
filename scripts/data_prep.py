# scripts/data_prep.py
import pandas as pd
import os
import joblib

os.makedirs("models", exist_ok=True)
products = pd.read_csv("data/products.csv")
orders = pd.read_csv("data/orders.csv")
retailers = pd.read_csv("data/retailers.csv")

# aggregate order quantities per retailer-product
agg = orders.groupby(["retailer_id","product_id"])["quantity"].sum().reset_index()

# create pivot (users x items)
pivot = agg.pivot_table(index="retailer_id", columns="product_id", values="quantity", fill_value=0)

# save for modelling
pivot.to_csv("models/user_item_matrix.csv")
products.to_csv("models/products.csv", index=False)
joblib.dump({"pivot_shape": pivot.shape}, "models/meta.pkl")

print("Saved pivot and product files in models/")

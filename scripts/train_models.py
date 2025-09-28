# scripts/train_models.py
import pandas as pd
import numpy as np
import joblib
import os
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.feature_extraction.text import TfidfVectorizer
from scipy import sparse

os.makedirs("models", exist_ok=True)

# load prepared files
pivot = pd.read_csv("models/user_item_matrix.csv", index_col=0)
products = pd.read_csv("models/products.csv")

# --- Item-based collaborative filtering (item-item cosine)
item_user = pivot.T  # index=product_id, columns=retailer_id
item_user_values = item_user.values
# compute cosine similarity between items
item_sim = cosine_similarity(item_user_values)
# Save as numpy
np.save("models/item_sim.npy", item_sim)
print("Saved models/item_sim.npy (shape", item_sim.shape, ")")

# mappings
product_ids = list(item_user.index)
product_to_index = {pid: idx for idx,pid in enumerate(product_ids)}
index_to_product = {idx: pid for pid,idx in product_to_index.items()}
joblib.dump({"product_to_index": product_to_index, "index_to_product": index_to_product}, "models/mappings.pkl")

# --- Content-based (TF-IDF on description + category + brand + tags)
products['content'] = products[['name','description','category','brand','tags']].fillna("").agg(" ".join, axis=1)
tfidf = TfidfVectorizer(max_features=5000, ngram_range=(1,2))
product_vectors = tfidf.fit_transform(products['content'])
joblib.dump(tfidf, "models/tfidf.pkl")
sparse.save_npz("models/product_vectors.npz", product_vectors)
print("Saved TF-IDF and product vectors in models/")

print("Training complete.")

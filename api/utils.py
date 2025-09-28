import pandas as pd
import numpy as np
import joblib
from scipy import sparse
from sklearn.metrics.pairwise import cosine_similarity

# --- Load models and data
item_sim = np.load("models/item_sim.npy")
mappings = joblib.load("models/mappings.pkl")
product_vectors = sparse.load_npz("models/product_vectors.npz")
tfidf = joblib.load("models/tfidf.pkl")
products = pd.read_csv("models/products.csv")

product_to_index = mappings["product_to_index"]
index_to_product = mappings["index_to_product"]

# --- Recommendation functions
# --- Recommendation functions
IMAGE_MAP = {
    "P1": "https://external-content.duckduckgo.com/iu/?u=https%3A%2F%2Ftse3.mm.bing.net%2Fth%3Fid%3DOIF.xlvKAFJPaVw%252bvdSApte6iA%26pid%3DApi&f=1&ipt=66bbe42e8076a64701738652b4c610ab39cb5768e43ab1ccf734a9f199942fd2&ipo=images",
    "P2": "https://external-content.duckduckgo.com/iu/?u=https%3A%2F%2Ftse3.mm.bing.net%2Fth%2Fid%2FOIF.cZ6J2EQXzV6YA9ciCLShIA%3Fpid%3DApi&f=1&ipt=2606a0868b45e214b5e0307ba7bc39f5f0209a5f5111e50fde4891d7d2688f2b&ipo=images",
    "P3": "https://your-correct-url-3.jpg",
    # ... add for all product_ids in products.csv
}

def add_image_info(df):
    df = df.copy()
    df["image"] = df["product_id"].apply(
        lambda pid: IMAGE_MAP.get(pid, "https://via.placeholder.com/120x120.png?text=" + pid)
    )
    return df


def recommend_items_collab(retailer_id, user_item_matrix, top_n=10):
    if retailer_id not in user_item_matrix.index:
        return []
    user_vector = user_item_matrix.loc[retailer_id].values
    scores = user_vector @ item_sim  # dot product
    top_idx = np.argsort(-scores)[:top_n]
    recommended_ids = [index_to_product[idx] for idx in top_idx]
    recommended_products = products[products['product_id'].isin(recommended_ids)]
    recommended_products = add_image_info(recommended_products)
    return recommended_products[['product_id','name','category','brand','price','image']].to_dict(orient='records')

def recommend_items_content(product_id, top_n=10):
    if product_id not in product_to_index:
        return []
    idx = product_to_index[product_id]
    vec = product_vectors[idx]
    sim_scores = cosine_similarity(product_vectors, vec)
    top_idx = np.argsort(-sim_scores.flatten())[:top_n]
    recommended_ids = [index_to_product[i] for i in top_idx]
    recommended_products = products[products['product_id'].isin(recommended_ids)]
    recommended_products = add_image_info(recommended_products)
    return recommended_products[['product_id','name','category','brand','price','image']].to_dict(orient='records')

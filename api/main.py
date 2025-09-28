from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .utils import recommend_items_collab, recommend_items_content
import pandas as pd

app = FastAPI()

# Allow frontend (Vite) to access API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load user-item matrix for collab filtering
user_item_matrix = pd.read_csv("models/user_item_matrix.csv", index_col=0)

@app.get("/recommend/collab/{retailer_id}")
def get_collab(retailer_id: str):
    items = recommend_items_collab(retailer_id, user_item_matrix)
    return {"recommendations": items}

@app.get("/recommend/content/{product_id}")
def get_content(product_id: str):
    items = recommend_items_content(product_id)
    return {"recommendations": items}

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Simple Inventory API")

# 1. Define the data schema using Pydantic
class Item(BaseModel):
    name: str = Field(..., min_length=1, example="Mechanical Keyboard")
    price: float = Field(..., gt=0, example=99.99)
    in_stock: bool = True
    tags: list[str] = []

# 2. Fake in-memory database pre-loaded with sample data
fake_db: dict[int, Item] = {
    1: Item(name="Wireless Mouse", price=29.99, in_stock=True, tags=["electronics", "office"]),
    2: Item(name="USB-C Hub", price=45.50, in_stock=False, tags=["accessories"]),
}

@app.get("/")
def read_root():
    return {"message": "Welcome to the Inventory API. Visit /docs to test endpoints."}

# 3. Get all items (with optional search filter 'q')
@app.get("/items")
def list_items(q: str | None = None):
    if q:
        return {
            item_id: item 
            for item_id, item in fake_db.items() 
            if q.lower() in item.name.lower()
        }
    return fake_db

# 4. Get a single item by ID (expanded from your snippet)
@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    if item_id not in fake_db:
        raise HTTPException(status_code=404, detail="Item not found")
    return {"item_id": item_id, "item": fake_db[item_id], "query_note": q}

# 5. Create a new item
@app.post("/items/{item_id}", status_code=201)
def create_item(item_id: int, item: Item):
    if item_id in fake_db:
        raise HTTPException(status_code=400, detail="Item ID already exists")
    fake_db[item_id] = item
    return {"message": "Item created", "item_id": item_id, "item": item}

# 6. Update an existing item
@app.put("/items/{item_id}")
def update_item(item_id: int, item: Item):
    if item_id not in fake_db:
        raise HTTPException(status_code=404, detail="Item not found")
    fake_db[item_id] = item
    return {"message": "Item updated", "item_id": item_id, "item": item}

# 7. Delete an item
@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    if item_id not in fake_db:
        raise HTTPException(status_code=404, detail="Item not found")
    deleted = fake_db.pop(item_id)
    return {"message": "Item deleted", "deleted_item": deleted}

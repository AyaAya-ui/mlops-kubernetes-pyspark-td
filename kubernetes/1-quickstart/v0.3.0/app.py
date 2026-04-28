from fastapi import FastAPI

app = FastAPI(title="API v0.3.0")

items_db = [
    {"id": 1, "name": "Kubernetes"},
    {"id": 2, "name": "Docker"},
    {"id": 3, "name": "Python"},
]


@app.get("/")
async def root():
    return {"message": "Hello World", "version": "0.3.0"}


@app.get("/version")
async def version():
    return {"version": "0.3.0"}


@app.get("/health")
async def health():
    return {"status": "healthy", "version": "0.3.0"}


@app.get("/items")
async def list_items():
    return {"items": items_db, "version": "0.3.0"}


@app.get("/items/{item_id}")
async def get_item(item_id: int):
    item = next((i for i in items_db if i["id"] == item_id), None)
    if item is None:
        return {"error": "Item not found"}, 404
    return item

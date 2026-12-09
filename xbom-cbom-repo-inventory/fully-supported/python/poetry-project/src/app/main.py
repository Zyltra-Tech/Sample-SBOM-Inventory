# src/app/main.py
from fastapi import FastAPI
import uvicorn
from pydantic import BaseModel
import httpx
from app.models import Item

app = FastAPI(title="XBOM Sample Poetry API")

@app.get("/items/{item_id}", response_model=Item)
async def read_item(item_id: int):
    return Item(id=item_id, name="Test Item", price=19.99)

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)

"""
FastAPI Implementation - Assignment 4
A simple API with GET and PUT endpoints
"""
# Assignment 4 - FastAPI Implementation

from typing import Union
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="FastAPI Assignment",
    description="Simple API implementation for Assignment 4",
    version="1.0.0"
)


class Item(BaseModel):
    """Item model for PUT requests"""
    name: str
    price: float
    is_offer: Union[bool, None] = None


@app.get("/")
def read_root():
    """
    Root endpoint
    Returns a simple greeting message
    """
    return {"Hello": "World"}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: Union[str, None] = None):
    """
    Get item by ID with optional query parameter

    - **item_id**: ID of the item (integer)
    - **q**: Optional query string
    """
    return {"item_id": item_id, "q": q}


@app.put("/items/{item_id}")
def update_item(item_id: int, item: Item):
    """
    Update an item with PUT request

    - **item_id**: ID of the item to update
    - **item**: Item data (name, price, is_offer)
    """
    return {
        "item_name": item.name,
        "item_id": item_id,
        "price": item.price,
        "is_offer": item.is_offer
    }


@app.get("/health")
def health_check():
    """
    Health check endpoint
    Returns API status
    """
    return {"status": "healthy", "message": "API is running"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8000, reload=True)
from fastapi import FastAPI, HTTPException, status
from typing import List
from models import FoodItem, FoodItemCreate, FoodItemUpdate, FoodCategory
from database import (
    create_food_item,
    get_all_food_items,
    get_food_item_by_id,
    update_food_item,
    delete_food_item,
    get_food_items_by_category,
    initialize_sample_data
)

app = FastAPI(
    title="Food Menu Management API",
    description="A simple API for managing restaurant menu items",
    version="1.0.0"
)

# Initialize sample data on startup
@app.on_event("startup")
async def startup_event():
    initialize_sample_data()


@app.get("/", tags=["Root"])
async def root():
    """Root endpoint with API information."""
    return {
        "message": "Food Menu Management API",
        "version": "1.0.0",
        "endpoints": {
            "GET /menu": "Get all menu items",
            "GET /menu/{item_id}": "Get specific menu item",
            "POST /menu": "Add new menu item",
            "PUT /menu/{item_id}": "Update existing menu item",
            "DELETE /menu/{item_id}": "Remove menu item",
            "GET /menu/category/{category}": "Get items by category"
        }
    }


@app.get("/menu", response_model=List[FoodItem], tags=["Menu"])
async def get_menu():
    """Get all menu items."""
    return get_all_food_items()


@app.get("/menu/{item_id}", response_model=FoodItem, tags=["Menu"])
async def get_menu_item(item_id: int):
    """Get a specific menu item by ID."""
    item = get_food_item_by_id(item_id)
    if not item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Menu item with ID {item_id} not found"
        )
    return item


@app.post("/menu", response_model=FoodItem, status_code=status.HTTP_201_CREATED, tags=["Menu"])
async def add_menu_item(item: FoodItemCreate):
    """Add a new menu item (staff only)."""
    try:
        return create_food_item(item)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )


@app.put("/menu/{item_id}", response_model=FoodItem, tags=["Menu"])
async def update_menu_item(item_id: int, item_update: FoodItemUpdate):
    """Update an existing menu item."""
    try:
        updated_item = update_food_item(item_id, item_update)
        if not updated_item:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Menu item with ID {item_id} not found"
            )
        return updated_item
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )


@app.delete("/menu/{item_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["Menu"])
async def delete_menu_item(item_id: int):
    """Remove a menu item from the menu."""
    success = delete_food_item(item_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Menu item with ID {item_id} not found"
        )


@app.get("/menu/category/{category}", response_model=List[FoodItem], tags=["Menu"])
async def get_menu_by_category(category: FoodCategory):
    """Get all menu items in a specific category."""
    items = get_food_items_by_category(category)
    return items


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000) 
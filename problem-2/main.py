from fastapi import FastAPI, HTTPException, status
from typing import List
from datetime import datetime
from models import (
    FoodItem, FoodItemCreate, FoodItemUpdate, FoodCategory,
    Order, OrderCreate, OrderStatusUpdate, OrderStatus,
    FoodItemResponse, OrderResponse, OrderSummaryResponse, ErrorResponse
)
from database import (
    # Food item operations
    create_food_item, get_all_food_items, get_food_item_by_id,
    update_food_item, delete_food_item, get_food_items_by_category,
    # Order operations
    create_order, get_all_orders, get_order_by_id, update_order_status,
    create_order_response, create_order_summary_response,
    # Initialization
    initialize_sample_data
)

app = FastAPI(
    title="Restaurant Management API",
    description="A comprehensive API for managing restaurant menu and customer orders with nested models",
    version="2.0.0"
)

# Initialize sample data on startup
@app.on_event("startup")
async def startup_event():
    initialize_sample_data()


@app.get("/", tags=["Root"])
async def root():
    """Root endpoint with API information."""
    return {
        "message": "Restaurant Management API",
        "version": "2.0.0",
        "endpoints": {
            "Menu Management": {
                "GET /menu": "Get all menu items",
                "GET /menu/{item_id}": "Get specific menu item",
                "POST /menu": "Add new menu item",
                "PUT /menu/{item_id}": "Update existing menu item",
                "DELETE /menu/{item_id}": "Remove menu item",
                "GET /menu/category/{category}": "Get items by category"
            },
            "Order Management": {
                "POST /orders": "Create new order",
                "GET /orders": "Get all orders",
                "GET /orders/{order_id}": "Get specific order details",
                "PUT /orders/{order_id}/status": "Update order status"
            }
        }
    }


# Menu Management Endpoints
@app.get("/menu", response_model=List[FoodItemResponse], tags=["Menu"])
async def get_menu():
    """Get all menu items."""
    return get_all_food_items()


@app.get("/menu/{item_id}", response_model=FoodItemResponse, tags=["Menu"])
async def get_menu_item(item_id: int):
    """Get a specific menu item by ID."""
    item = get_food_item_by_id(item_id)
    if not item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Menu item with ID {item_id} not found"
        )
    return item


@app.post("/menu", response_model=FoodItemResponse, status_code=status.HTTP_201_CREATED, tags=["Menu"])
async def add_menu_item(item: FoodItemCreate):
    """Add a new menu item."""
    try:
        return create_food_item(item)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )


@app.put("/menu/{item_id}", response_model=FoodItemResponse, tags=["Menu"])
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


@app.get("/menu/category/{category}", response_model=List[FoodItemResponse], tags=["Menu"])
async def get_menu_by_category(category: FoodCategory):
    """Get all menu items in a specific category."""
    items = get_food_items_by_category(category)
    return items


# Order Management Endpoints
@app.post("/orders", response_model=OrderResponse, status_code=status.HTTP_201_CREATED, tags=["Orders"])
async def create_new_order(order_data: OrderCreate):
    """Create a new customer order."""
    try:
        order = create_order(order_data)
        return create_order_response(order)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )


@app.get("/orders", response_model=List[OrderSummaryResponse], tags=["Orders"])
async def get_all_orders():
    """Get all orders with summary information."""
    orders = get_all_orders()
    return [create_order_summary_response(order) for order in orders]


@app.get("/orders/{order_id}", response_model=OrderResponse, tags=["Orders"])
async def get_order_details(order_id: int):
    """Get detailed information about a specific order."""
    order = get_order_by_id(order_id)
    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Order with ID {order_id} not found"
        )
    return create_order_response(order)


@app.put("/orders/{order_id}/status", response_model=OrderResponse, tags=["Orders"])
async def update_order_status_endpoint(order_id: int, status_update: OrderStatusUpdate):
    """Update the status of an existing order."""
    try:
        updated_order = update_order_status(order_id, status_update)
        if not updated_order:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Order with ID {order_id} not found"
            )
        return create_order_response(updated_order)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )


# Error handling
@app.exception_handler(ValueError)
async def value_error_handler(request, exc):
    """Handle ValueError exceptions."""
    return ErrorResponse(
        detail=str(exc),
        error_code="VALIDATION_ERROR",
        timestamp=datetime.now()
    )


@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    """Handle HTTPException."""
    return ErrorResponse(
        detail=exc.detail,
        error_code=f"HTTP_{exc.status_code}",
        timestamp=datetime.now()
    )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000) 
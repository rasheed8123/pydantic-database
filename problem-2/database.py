from typing import Dict, List, Optional
from decimal import Decimal
from datetime import datetime
from models import (
    FoodItem, FoodItemCreate, FoodItemUpdate, FoodCategory,
    Order, OrderCreate, OrderStatus, OrderStatusUpdate,
    OrderResponse, OrderSummaryResponse, OrderItemResponse
)

# In-memory databases
menu_db: Dict[int, FoodItem] = {}
orders_db: Dict[int, Order] = {}
current_food_id = 1
current_order_id = 1


def get_next_food_id() -> int:
    """Generate the next unique ID for a food item."""
    global current_food_id
    current_food_id += 1
    return current_food_id


def get_next_order_id() -> int:
    """Generate the next unique ID for an order."""
    global current_order_id
    current_order_id += 1
    return current_order_id


# Food Item Operations
def create_food_item(item: FoodItemCreate) -> FoodItem:
    """Create a new food item in the database."""
    global current_food_id
    food_item = FoodItem(
        id=current_food_id,
        **item.dict()
    )
    menu_db[current_food_id] = food_item
    current_food_id += 1
    return food_item


def get_all_food_items() -> List[FoodItem]:
    """Get all food items from the database."""
    return list(menu_db.values())


def get_food_item_by_id(item_id: int) -> Optional[FoodItem]:
    """Get a specific food item by ID."""
    return menu_db.get(item_id)


def update_food_item(item_id: int, item_update: FoodItemUpdate) -> Optional[FoodItem]:
    """Update an existing food item."""
    if item_id not in menu_db:
        return None
    
    existing_item = menu_db[item_id]
    update_data = item_update.dict(exclude_unset=True)
    
    # Create a new FoodItem with updated data
    updated_item = FoodItem(
        id=item_id,
        name=update_data.get('name', existing_item.name),
        description=update_data.get('description', existing_item.description),
        category=update_data.get('category', existing_item.category),
        price=update_data.get('price', existing_item.price),
        is_available=update_data.get('is_available', existing_item.is_available),
        preparation_time=update_data.get('preparation_time', existing_item.preparation_time),
        ingredients=update_data.get('ingredients', existing_item.ingredients),
        calories=update_data.get('calories', existing_item.calories),
        is_vegetarian=update_data.get('is_vegetarian', existing_item.is_vegetarian),
        is_spicy=update_data.get('is_spicy', existing_item.is_spicy)
    )
    
    menu_db[item_id] = updated_item
    return updated_item


def delete_food_item(item_id: int) -> bool:
    """Delete a food item from the database."""
    if item_id in menu_db:
        del menu_db[item_id]
        return True
    return False


def get_food_items_by_category(category: FoodCategory) -> List[FoodItem]:
    """Get all food items in a specific category."""
    return [item for item in menu_db.values() if item.category == category]


# Order Operations
def create_order(order_data: OrderCreate) -> Order:
    """Create a new order in the database."""
    global current_order_id
    now = datetime.now()
    
    # Validate that all food items exist
    for item in order_data.items:
        if item.food_item_id not in menu_db:
            raise ValueError(f"Food item with ID {item.food_item_id} not found")
        food_item = menu_db[item.food_item_id]
        if not food_item.is_available:
            raise ValueError(f"Food item '{food_item.name}' is not available")
    
    order = Order(
        id=current_order_id,
        customer=order_data.customer,
        items=order_data.items,
        status=OrderStatus.PENDING,
        created_at=now,
        updated_at=now
    )
    
    orders_db[current_order_id] = order
    current_order_id += 1
    return order


def get_all_orders() -> List[Order]:
    """Get all orders from the database."""
    return list(orders_db.values())


def get_order_by_id(order_id: int) -> Optional[Order]:
    """Get a specific order by ID."""
    return orders_db.get(order_id)


def update_order_status(order_id: int, status_update: OrderStatusUpdate) -> Optional[Order]:
    """Update the status of an existing order."""
    if order_id not in orders_db:
        return None
    
    order = orders_db[order_id]
    order.status = status_update.status
    order.updated_at = datetime.now()
    
    orders_db[order_id] = order
    return order


def delete_order(order_id: int) -> bool:
    """Delete an order from the database."""
    if order_id in orders_db:
        del orders_db[order_id]
        return True
    return False


# Response Model Helpers
def create_order_response(order: Order) -> OrderResponse:
    """Create an OrderResponse from an Order with enriched item data."""
    order_items_response = []
    
    for item in order.items:
        food_item = menu_db.get(item.food_item_id)
        order_item_response = OrderItemResponse(
            food_item_id=item.food_item_id,
            quantity=item.quantity,
            special_instructions=item.special_instructions,
            item_name=food_item.name if food_item else None,
            item_price=food_item.price if food_item else None
        )
        order_items_response.append(order_item_response)
    
    return OrderResponse(
        id=order.id,
        customer=order.customer,
        items=order_items_response,
        status=order.status,
        created_at=order.created_at,
        updated_at=order.updated_at,
        total_items=order.total_items,
        estimated_preparation_time=order.estimated_preparation_time
    )


def create_order_summary_response(order: Order) -> OrderSummaryResponse:
    """Create an OrderSummaryResponse from an Order."""
    return OrderSummaryResponse(
        id=order.id,
        customer_name=order.customer.name,
        customer_email=order.customer.email,
        status=order.status,
        total_items=order.total_items,
        created_at=order.created_at
    )


# Initialize with sample data
def initialize_sample_data():
    """Initialize the database with sample food items."""
    sample_items = [
        FoodItemCreate(
            name="Margherita Pizza",
            description="Classic Italian pizza with tomato sauce, mozzarella cheese, and fresh basil",
            category=FoodCategory.MAIN_COURSE,
            price=Decimal("18.99"),
            preparation_time=25,
            ingredients=["pizza dough", "tomato sauce", "mozzarella cheese", "fresh basil", "olive oil"],
            calories=285,
            is_vegetarian=True,
            is_spicy=False
        ),
        FoodItemCreate(
            name="Chicken Caesar Salad",
            description="Fresh romaine lettuce with grilled chicken, parmesan cheese, and caesar dressing",
            category=FoodCategory.MAIN_COURSE,
            price=Decimal("14.50"),
            preparation_time=15,
            ingredients=["romaine lettuce", "grilled chicken", "parmesan cheese", "caesar dressing", "croutons"],
            calories=320,
            is_vegetarian=False,
            is_spicy=False
        ),
        FoodItemCreate(
            name="Chocolate Lava Cake",
            description="Warm chocolate cake with molten center, served with vanilla ice cream",
            category=FoodCategory.DESSERT,
            price=Decimal("8.99"),
            preparation_time=20,
            ingredients=["dark chocolate", "butter", "eggs", "flour", "sugar", "vanilla ice cream"],
            calories=450,
            is_vegetarian=True,
            is_spicy=False
        ),
        FoodItemCreate(
            name="Iced Latte",
            description="Smooth espresso with cold milk and ice",
            category=FoodCategory.BEVERAGE,
            price=Decimal("4.50"),
            preparation_time=5,
            ingredients=["espresso", "cold milk", "ice"],
            calories=120,
            is_vegetarian=True,
            is_spicy=False
        ),
        FoodItemCreate(
            name="Spicy Buffalo Wings",
            description="Crispy chicken wings tossed in spicy buffalo sauce",
            category=FoodCategory.APPETIZER,
            price=Decimal("12.99"),
            preparation_time=30,
            ingredients=["chicken wings", "buffalo sauce", "butter", "celery", "blue cheese dip"],
            calories=380,
            is_vegetarian=False,
            is_spicy=True
        )
    ]
    
    for item in sample_items:
        create_food_item(item) 
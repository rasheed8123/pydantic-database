from typing import Dict, List, Optional
from decimal import Decimal
from models import FoodItem, FoodItemCreate, FoodItemUpdate, FoodCategory

# In-memory database
menu_db: Dict[int, FoodItem] = {}
current_id = 1


def get_next_id() -> int:
    """Generate the next unique ID for a food item."""
    global current_id
    current_id += 1
    return current_id


def create_food_item(item: FoodItemCreate) -> FoodItem:
    """Create a new food item in the database."""
    global current_id
    food_item = FoodItem(
        id=current_id,
        **item.dict()
    )
    menu_db[current_id] = food_item
    current_id += 1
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


# Initialize with some sample data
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
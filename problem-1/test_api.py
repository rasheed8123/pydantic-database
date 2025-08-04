import requests
import json
from decimal import Decimal
from models import FoodCategory

# Base URL for the API
BASE_URL = "http://localhost:8000"

def test_valid_data():
    """Test creating a Margherita Pizza with all valid information."""
    print("\n=== Test: Valid Data ===")
    
    data = {
        "name": "Margherita Pizza",
        "description": "Classic Italian pizza with tomato sauce, mozzarella cheese, and fresh basil",
        "category": "main_course",
        "price": "18.99",
        "preparation_time": 25,
        "ingredients": ["pizza dough", "tomato sauce", "mozzarella cheese", "fresh basil", "olive oil"],
        "calories": 285,
        "is_vegetarian": True,
        "is_spicy": False
    }
    
    response = requests.post(f"{BASE_URL}/menu", json=data)
    print(f"Status Code: {response.status_code}")
    if response.status_code == 201:
        result = response.json()
        print(f"✅ Success: Created item with ID {result['id']}")
        print(f"   Name: {result['name']}")
        print(f"   Price Category: {result['price_category']}")
        print(f"   Dietary Info: {result['dietary_info']}")
    else:
        print(f"❌ Failed: {response.text}")


def test_invalid_price():
    """Test creating item with price $0.50 (should fail)."""
    print("\n=== Test: Invalid Price ===")
    
    data = {
        "name": "Test Item",
        "description": "A test item with invalid price",
        "category": "main_course",
        "price": "0.50",
        "preparation_time": 20,
        "ingredients": ["test ingredient"],
        "is_vegetarian": False,
        "is_spicy": False
    }
    
    response = requests.post(f"{BASE_URL}/menu", json=data)
    print(f"Status Code: {response.status_code}")
    if response.status_code == 400:
        print(f"✅ Success: Correctly rejected invalid price")
        print(f"   Error: {response.json()['detail']}")
    else:
        print(f"❌ Failed: Should have rejected invalid price")


def test_invalid_category():
    """Test marking a beverage as spicy (should fail)."""
    print("\n=== Test: Invalid Category (Spicy Beverage) ===")
    
    data = {
        "name": "Spicy Coffee",
        "description": "A coffee that shouldn't be spicy",
        "category": "beverage",
        "price": "5.99",
        "preparation_time": 5,
        "ingredients": ["coffee beans", "water"],
        "is_vegetarian": True,
        "is_spicy": True
    }
    
    response = requests.post(f"{BASE_URL}/menu", json=data)
    print(f"Status Code: {response.status_code}")
    if response.status_code == 400:
        print(f"✅ Success: Correctly rejected spicy beverage")
        print(f"   Error: {response.json()['detail']}")
    else:
        print(f"❌ Failed: Should have rejected spicy beverage")


def test_missing_ingredients():
    """Test creating item with empty ingredients list."""
    print("\n=== Test: Missing Ingredients ===")
    
    data = {
        "name": "Empty Item",
        "description": "An item with no ingredients",
        "category": "main_course",
        "price": "10.00",
        "preparation_time": 15,
        "ingredients": [],
        "is_vegetarian": False,
        "is_spicy": False
    }
    
    response = requests.post(f"{BASE_URL}/menu", json=data)
    print(f"Status Code: {response.status_code}")
    if response.status_code == 422:
        print(f"✅ Success: Correctly rejected empty ingredients list")
        print(f"   Error: Validation error for ingredients")
    else:
        print(f"❌ Failed: Should have rejected empty ingredients list")


def test_invalid_name():
    """Test creating item with name 'Pizza123!' (should fail)."""
    print("\n=== Test: Invalid Name ===")
    
    data = {
        "name": "Pizza123!",
        "description": "A pizza with invalid name",
        "category": "main_course",
        "price": "15.00",
        "preparation_time": 20,
        "ingredients": ["dough", "sauce"],
        "is_vegetarian": False,
        "is_spicy": False
    }
    
    response = requests.post(f"{BASE_URL}/menu", json=data)
    print(f"Status Code: {response.status_code}")
    if response.status_code == 400:
        print(f"✅ Success: Correctly rejected invalid name")
        print(f"   Error: {response.json()['detail']}")
    else:
        print(f"❌ Failed: Should have rejected invalid name")


def test_get_all_menu():
    """Test getting all menu items."""
    print("\n=== Test: Get All Menu Items ===")
    
    response = requests.get(f"{BASE_URL}/menu")
    print(f"Status Code: {response.status_code}")
    if response.status_code == 200:
        items = response.json()
        print(f"✅ Success: Retrieved {len(items)} menu items")
        for item in items[:3]:  # Show first 3 items
            print(f"   - {item['name']} (${item['price']})")
    else:
        print(f"❌ Failed: {response.text}")


def test_get_menu_by_category():
    """Test getting menu items by category."""
    print("\n=== Test: Get Menu by Category ===")
    
    category = "main_course"
    response = requests.get(f"{BASE_URL}/menu/category/{category}")
    print(f"Status Code: {response.status_code}")
    if response.status_code == 200:
        items = response.json()
        print(f"✅ Success: Retrieved {len(items)} {category} items")
        for item in items:
            print(f"   - {item['name']} (${item['price']})")
    else:
        print(f"❌ Failed: {response.text}")


def test_get_specific_item():
    """Test getting a specific menu item."""
    print("\n=== Test: Get Specific Menu Item ===")
    
    item_id = 1
    response = requests.get(f"{BASE_URL}/menu/{item_id}")
    print(f"Status Code: {response.status_code}")
    if response.status_code == 200:
        item = response.json()
        print(f"✅ Success: Retrieved item {item_id}")
        print(f"   Name: {item['name']}")
        print(f"   Price: ${item['price']}")
        print(f"   Category: {item['category']}")
        print(f"   Price Category: {item['price_category']}")
        print(f"   Dietary Info: {item['dietary_info']}")
    else:
        print(f"❌ Failed: {response.text}")


def test_update_menu_item():
    """Test updating a menu item."""
    print("\n=== Test: Update Menu Item ===")
    
    item_id = 1
    update_data = {
        "price": "20.99",
        "description": "Updated description for Margherita Pizza"
    }
    
    response = requests.put(f"{BASE_URL}/menu/{item_id}", json=update_data)
    print(f"Status Code: {response.status_code}")
    if response.status_code == 200:
        item = response.json()
        print(f"✅ Success: Updated item {item_id}")
        print(f"   New Price: ${item['price']}")
        print(f"   New Description: {item['description']}")
    else:
        print(f"❌ Failed: {response.text}")


def test_delete_menu_item():
    """Test deleting a menu item."""
    print("\n=== Test: Delete Menu Item ===")
    
    # First create a test item to delete
    test_data = {
        "name": "Test Item to Delete",
        "description": "This item will be deleted",
        "category": "appetizer",
        "price": "5.00",
        "preparation_time": 10,
        "ingredients": ["test ingredient"],
        "is_vegetarian": True,
        "is_spicy": False
    }
    
    create_response = requests.post(f"{BASE_URL}/menu", json=test_data)
    if create_response.status_code == 201:
        created_item = create_response.json()
        item_id = created_item['id']
        
        # Now delete it
        delete_response = requests.delete(f"{BASE_URL}/menu/{item_id}")
        print(f"Delete Status Code: {delete_response.status_code}")
        if delete_response.status_code == 204:
            print(f"✅ Success: Deleted item {item_id}")
        else:
            print(f"❌ Failed to delete: {delete_response.text}")
    else:
        print(f"❌ Failed to create test item: {create_response.text}")


def test_vegetarian_calories_validation():
    """Test vegetarian item with high calories (should fail)."""
    print("\n=== Test: Vegetarian Calories Validation ===")
    
    data = {
        "name": "High Calorie Vegetarian",
        "description": "A vegetarian item with too many calories",
        "category": "main_course",
        "price": "25.00",
        "preparation_time": 30,
        "ingredients": ["cheese", "pasta", "cream"],
        "calories": 900,
        "is_vegetarian": True,
        "is_spicy": False
    }
    
    response = requests.post(f"{BASE_URL}/menu", json=data)
    print(f"Status Code: {response.status_code}")
    if response.status_code == 400:
        print(f"✅ Success: Correctly rejected vegetarian item with high calories")
        print(f"   Error: {response.json()['detail']}")
    else:
        print(f"❌ Failed: Should have rejected vegetarian item with high calories")


def test_beverage_prep_time_validation():
    """Test beverage with long preparation time (should fail)."""
    print("\n=== Test: Beverage Preparation Time Validation ===")
    
    data = {
        "name": "Slow Coffee",
        "description": "A coffee that takes too long to prepare",
        "category": "beverage",
        "price": "4.50",
        "preparation_time": 15,
        "ingredients": ["coffee beans", "water"],
        "is_vegetarian": True,
        "is_spicy": False
    }
    
    response = requests.post(f"{BASE_URL}/menu", json=data)
    print(f"Status Code: {response.status_code}")
    if response.status_code == 400:
        print(f"✅ Success: Correctly rejected beverage with long prep time")
        print(f"   Error: {response.json()['detail']}")
    else:
        print(f"❌ Failed: Should have rejected beverage with long prep time")


def run_all_tests():
    """Run all test cases."""
    print("🧪 Running Food Menu Management API Tests")
    print("=" * 50)
    
    # Test basic functionality
    test_get_all_menu()
    test_get_specific_item()
    test_get_menu_by_category()
    
    # Test valid data creation
    test_valid_data()
    
    # Test validation cases
    test_invalid_price()
    test_invalid_category()
    test_missing_ingredients()
    test_invalid_name()
    test_vegetarian_calories_validation()
    test_beverage_prep_time_validation()
    
    # Test update and delete operations
    test_update_menu_item()
    test_delete_menu_item()
    
    print("\n" + "=" * 50)
    print("✅ All tests completed!")


if __name__ == "__main__":
    run_all_tests() 
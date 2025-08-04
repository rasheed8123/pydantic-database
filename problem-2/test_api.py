import requests
import json
from decimal import Decimal
from datetime import datetime

# Base URL for the API
BASE_URL = "http://localhost:8000"

def test_root_endpoint():
    """Test the root endpoint."""
    print("Testing root endpoint...")
    response = requests.get(f"{BASE_URL}/")
    assert response.status_code == 200
    data = response.json()
    assert "message" in data
    assert "endpoints" in data
    print("✅ Root endpoint test passed")

def test_menu_endpoints():
    """Test menu management endpoints."""
    print("\nTesting menu endpoints...")
    
    # Test GET /menu
    response = requests.get(f"{BASE_URL}/menu")
    assert response.status_code == 200
    menu_items = response.json()
    assert isinstance(menu_items, list)
    print("✅ GET /menu test passed")
    
    # Test GET /menu/{item_id}
    if menu_items:
        first_item = menu_items[0]
        item_id = first_item["id"]
        response = requests.get(f"{BASE_URL}/menu/{item_id}")
        assert response.status_code == 200
        item = response.json()
        assert item["id"] == item_id
        print("✅ GET /menu/{item_id} test passed")
    
    # Test GET /menu/category/{category}
    response = requests.get(f"{BASE_URL}/menu/category/main_course")
    assert response.status_code == 200
    category_items = response.json()
    assert isinstance(category_items, list)
    print("✅ GET /menu/category/{category} test passed")

def test_order_creation():
    """Test order creation with nested models."""
    print("\nTesting order creation...")
    
    # First, get available menu items
    response = requests.get(f"{BASE_URL}/menu")
    menu_items = response.json()
    
    if not menu_items:
        print("⚠️ No menu items available for testing orders")
        return
    
    # Create a test order
    order_data = {
        "customer": {
            "name": "John Doe",
            "email": "john.doe@example.com",
            "phone": "555-123-4567",
            "address": "123 Main St, City, State 12345"
        },
        "items": [
            {
                "food_item_id": menu_items[0]["id"],
                "quantity": 2,
                "special_instructions": "Extra cheese please"
            },
            {
                "food_item_id": menu_items[1]["id"] if len(menu_items) > 1 else menu_items[0]["id"],
                "quantity": 1,
                "special_instructions": None
            }
        ]
    }
    
    response = requests.post(f"{BASE_URL}/orders", json=order_data)
    assert response.status_code == 201
    order = response.json()
    
    # Validate nested model structure
    assert "id" in order
    assert "customer" in order
    assert "items" in order
    assert "status" in order
    assert "created_at" in order
    assert "updated_at" in order
    assert "total_items" in order
    assert "estimated_preparation_time" in order
    
    # Validate customer data
    customer = order["customer"]
    assert customer["name"] == "John Doe"
    assert customer["email"] == "john.doe@example.com"
    assert customer["phone"] == "555-123-4567"
    
    # Validate items data
    items = order["items"]
    assert len(items) == 2
    assert items[0]["quantity"] == 2
    assert items[0]["special_instructions"] == "Extra cheese please"
    assert items[1]["quantity"] == 1
    
    # Validate computed fields
    assert order["total_items"] == 3  # 2 + 1
    assert order["status"] == "pending"
    
    print("✅ Order creation test passed")
    return order["id"]

def test_order_retrieval(order_id):
    """Test order retrieval endpoints."""
    print(f"\nTesting order retrieval for order {order_id}...")
    
    # Test GET /orders (summary list)
    response = requests.get(f"{BASE_URL}/orders")
    assert response.status_code == 200
    orders = response.json()
    assert isinstance(orders, list)
    print("✅ GET /orders test passed")
    
    # Test GET /orders/{order_id} (detailed view)
    response = requests.get(f"{BASE_URL}/orders/{order_id}")
    assert response.status_code == 200
    order = response.json()
    
    # Validate detailed order structure
    assert order["id"] == order_id
    assert "customer" in order
    assert "items" in order
    assert "status" in order
    assert "created_at" in order
    assert "updated_at" in order
    assert "total_items" in order
    assert "estimated_preparation_time" in order
    
    # Validate that items have enriched data
    items = order["items"]
    for item in items:
        assert "food_item_id" in item
        assert "quantity" in item
        assert "special_instructions" in item
        assert "item_name" in item
        assert "item_price" in item
    
    print("✅ GET /orders/{order_id} test passed")

def test_order_status_update(order_id):
    """Test order status update."""
    print(f"\nTesting order status update for order {order_id}...")
    
    # Update order status
    status_update = {"status": "confirmed"}
    response = requests.put(f"{BASE_URL}/orders/{order_id}/status", json=status_update)
    assert response.status_code == 200
    updated_order = response.json()
    
    assert updated_order["status"] == "confirmed"
    assert updated_order["id"] == order_id
    
    # Test invalid status update
    invalid_status = {"status": "invalid_status"}
    response = requests.put(f"{BASE_URL}/orders/{order_id}/status", json=invalid_status)
    assert response.status_code == 422  # Validation error
    
    print("✅ Order status update test passed")

def test_validation_errors():
    """Test validation errors for nested models."""
    print("\nTesting validation errors...")
    
    # Test invalid customer email
    invalid_order = {
        "customer": {
            "name": "John Doe",
            "email": "invalid-email",
            "phone": "555-123-4567"
        },
        "items": [
            {
                "food_item_id": 1,
                "quantity": 1
            }
        ]
    }
    
    response = requests.post(f"{BASE_URL}/orders", json=invalid_order)
    assert response.status_code == 422
    print("✅ Invalid email validation test passed")
    
    # Test invalid quantity
    invalid_order = {
        "customer": {
            "name": "John Doe",
            "email": "john@example.com",
            "phone": "555-123-4567"
        },
        "items": [
            {
                "food_item_id": 1,
                "quantity": 25  # Exceeds maximum
            }
        ]
    }
    
    response = requests.post(f"{BASE_URL}/orders", json=invalid_order)
    assert response.status_code == 422
    print("✅ Invalid quantity validation test passed")
    
    # Test non-existent food item
    invalid_order = {
        "customer": {
            "name": "John Doe",
            "email": "john@example.com",
            "phone": "555-123-4567"
        },
        "items": [
            {
                "food_item_id": 999,  # Non-existent ID
                "quantity": 1
            }
        ]
    }
    
    response = requests.post(f"{BASE_URL}/orders", json=invalid_order)
    assert response.status_code == 400
    print("✅ Non-existent food item validation test passed")

def test_error_handling():
    """Test error handling for non-existent resources."""
    print("\nTesting error handling...")
    
    # Test non-existent menu item
    response = requests.get(f"{BASE_URL}/menu/999")
    assert response.status_code == 404
    print("✅ Non-existent menu item error test passed")
    
    # Test non-existent order
    response = requests.get(f"{BASE_URL}/orders/999")
    assert response.status_code == 404
    print("✅ Non-existent order error test passed")
    
    # Test non-existent order status update
    status_update = {"status": "confirmed"}
    response = requests.put(f"{BASE_URL}/orders/999/status", json=status_update)
    assert response.status_code == 404
    print("✅ Non-existent order status update error test passed")

def test_nested_model_access():
    """Test accessing nested model data."""
    print("\nTesting nested model data access...")
    
    # Create an order and test nested access
    order_data = {
        "customer": {
            "name": "Jane Smith",
            "email": "jane.smith@example.com",
            "phone": "555-987-6543"
        },
        "items": [
            {
                "food_item_id": 1,
                "quantity": 1,
                "special_instructions": "No onions"
            }
        ]
    }
    
    response = requests.post(f"{BASE_URL}/orders", json=order_data)
    assert response.status_code == 201
    order = response.json()
    
    # Test nested customer access
    customer = order["customer"]
    assert customer["name"] == "Jane Smith"
    assert customer["email"] == "jane.smith@example.com"
    
    # Test nested items access
    items = order["items"]
    assert len(items) == 1
    assert items[0]["quantity"] == 1
    assert items[0]["special_instructions"] == "No onions"
    
    # Test computed fields
    assert order["total_items"] == 1
    assert "estimated_preparation_time" in order
    
    print("✅ Nested model data access test passed")

def main():
    """Run all tests."""
    print("🚀 Starting Problem 2 API Tests")
    print("=" * 50)
    
    try:
        # Test basic endpoints
        test_root_endpoint()
        test_menu_endpoints()
        
        # Test order functionality
        order_id = test_order_creation()
        test_order_retrieval(order_id)
        test_order_status_update(order_id)
        
        # Test validation and error handling
        test_validation_errors()
        test_error_handling()
        test_nested_model_access()
        
        print("\n" + "=" * 50)
        print("🎉 All tests passed successfully!")
        print("✅ Nested model concepts working correctly")
        print("✅ Order management functionality working")
        print("✅ Validation and error handling working")
        
    except requests.exceptions.ConnectionError:
        print("❌ Error: Could not connect to the API server.")
        print("Make sure the server is running on http://localhost:8000")
        print("Run: python main.py")
    except Exception as e:
        print(f"❌ Test failed with error: {e}")

if __name__ == "__main__":
    main() 
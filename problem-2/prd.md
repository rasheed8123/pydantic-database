Problem Statement
Extend the basic system to handle customer orders. You'll manage both the menu and customer orders using nested models to show relationships. This is a simplified version focusing on nested model concepts without complex business logic.

Requirements:
Database Structure:
menu_db = {} - Dictionary storing FoodItem objects (same as Problem 1)
orders_db = {} - Dictionary storing Order objects
Orders contain nested customer info and order items
Additional API Endpoints:
POST /orders - Create new order
GET /orders - Get all orders
GET /orders/{order_id} - Get specific order details
PUT /orders/{order_id}/status - Update order status
Simple Nested Data Models
Keep the same FoodItem model from Problem 1 (no changes needed).

New Models with Simple Nesting:
Screenshot 2025-07-28 at 2.36.47 PM

Focus Areas for Learning
Nested Model Concepts:
Creating nested models: How Customer and OrderItem are embedded in Order
Validation in nested structures: How validation works across model levels
Accessing nested data: order.customer.name vs order.items[0].quantity
JSON serialization: How nested models convert to/from JSON
Simple Business Logic:
Computed properties: Calculate totals across nested items
Basic validation: Ensure order has items and valid data
Model relationships: How orders reference menu items by ID
Technical Implementation Guidelines
FastAPI Setup:
Screenshot 2025-07-28 at 2.37.48 PM

Error Handling:
Use appropriate HTTP status codes (200, 201, 400, 404, 422)
Return meaningful error messages
Handle ValidationError from Pydantic models
Implement custom exception handlers
Database Operations:
Screenshot 2025-07-28 at 2.39.30 PM

Response Models:
Create separate response models for different scenarios:

FoodItemResponse - For returning food items
OrderResponse - For returning orders
OrderSummaryResponse - For listing orders
ErrorResponse - For error messages
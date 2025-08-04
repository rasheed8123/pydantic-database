# Problem 2: Restaurant Management API with Nested Models

This project extends the basic food menu system to handle customer orders using nested Pydantic models. It demonstrates how to create complex data structures with validation across multiple levels.

## 🎯 Learning Objectives

### Nested Model Concepts
- **Creating nested models**: How `Customer` and `OrderItem` are embedded in `Order`
- **Validation in nested structures**: How validation works across model levels
- **Accessing nested data**: `order.customer.name` vs `order.items[0].quantity`
- **JSON serialization**: How nested models convert to/from JSON

### Simple Business Logic
- **Computed properties**: Calculate totals across nested items
- **Basic validation**: Ensure order has items and valid data
- **Model relationships**: How orders reference menu items by ID

## 🏗️ Architecture

### Database Structure
- `menu_db = {}` - Dictionary storing `FoodItem` objects
- `orders_db = {}` - Dictionary storing `Order` objects with nested customer info and order items

### Nested Model Structure
```
Order
├── Customer (nested)
│   ├── name
│   ├── email
│   ├── phone
│   └── address
└── items: List[OrderItem] (nested)
    ├── food_item_id
    ├── quantity
    └── special_instructions
```

## 📋 API Endpoints

### Menu Management
- `GET /menu` - Get all menu items
- `GET /menu/{item_id}` - Get specific menu item
- `POST /menu` - Add new menu item
- `PUT /menu/{item_id}` - Update existing menu item
- `DELETE /menu/{item_id}` - Remove menu item
- `GET /menu/category/{category}` - Get items by category

### Order Management
- `POST /orders` - Create new order
- `GET /orders` - Get all orders (summary view)
- `GET /orders/{order_id}` - Get specific order details
- `PUT /orders/{order_id}/status` - Update order status

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the Server
```bash
python main.py
```

The API will be available at `http://localhost:8000`

### 3. Test the API
```bash
python test_api.py
```

## 📊 Data Models

### Core Models

#### FoodItem
```python
class FoodItem(BaseModel):
    id: Optional[int] = None
    name: str
    description: str
    category: FoodCategory
    price: Decimal
    is_available: bool = True
    preparation_time: int
    ingredients: List[str]
    calories: Optional[int]
    is_vegetarian: bool = False
    is_spicy: bool = False
```

#### Customer (Nested in Order)
```python
class Customer(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    email: str = Field(..., regex=r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$')
    phone: str = Field(..., min_length=10, max_length=15)
    address: Optional[str] = Field(None, max_length=200)
```

#### OrderItem (Nested in Order)
```python
class OrderItem(BaseModel):
    food_item_id: int = Field(..., gt=0)
    quantity: int = Field(..., gt=0, le=20)
    special_instructions: Optional[str] = Field(None, max_length=200)
```

#### Order (Main Container)
```python
class Order(BaseModel):
    id: Optional[int] = None
    customer: Customer  # Nested model
    items: List[OrderItem] = Field(..., min_items=1)  # Nested list
    status: OrderStatus = OrderStatus.PENDING
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
```

### Response Models

#### FoodItemResponse
```python
class FoodItemResponse(BaseModel):
    id: int
    name: str
    description: str
    category: FoodCategory
    price: Decimal
    is_available: bool
    preparation_time: int
    ingredients: List[str]
    calories: Optional[int]
    is_vegetarian: bool
    is_spicy: bool
    price_category: str  # Computed field
    dietary_info: List[str]  # Computed field
```

#### OrderResponse
```python
class OrderResponse(BaseModel):
    id: int
    customer: Customer
    items: List[OrderItemResponse]  # Enriched with food item details
    status: OrderStatus
    created_at: datetime
    updated_at: datetime
    total_items: int  # Computed field
    estimated_preparation_time: int  # Computed field
```

## 🔍 Key Features

### 1. Nested Model Validation
- **Cross-level validation**: Customer email format, phone validation
- **Item validation**: Quantity limits, food item existence
- **Order validation**: Minimum items requirement

### 2. Computed Properties
- **Total items**: Sum of all item quantities
- **Preparation time**: Estimated based on items and quantities
- **Price category**: Budget/Mid-range/Premium based on price
- **Dietary info**: Vegetarian/Spicy flags

### 3. Model Relationships
- **Order → FoodItem**: Orders reference menu items by ID
- **Order → Customer**: Orders contain nested customer information
- **Order → OrderItem**: Orders contain list of order items

### 4. Error Handling
- **Validation errors**: 422 for invalid data
- **Not found errors**: 404 for missing resources
- **Business logic errors**: 400 for invalid operations
- **Custom error responses**: Structured error messages

## 📝 Usage Examples

### Create an Order
```bash
curl -X POST "http://localhost:8000/orders" \
  -H "Content-Type: application/json" \
  -d '{
    "customer": {
      "name": "John Doe",
      "email": "john.doe@example.com",
      "phone": "555-123-4567",
      "address": "123 Main St, City, State 12345"
    },
    "items": [
      {
        "food_item_id": 1,
        "quantity": 2,
        "special_instructions": "Extra cheese please"
      },
      {
        "food_item_id": 2,
        "quantity": 1
      }
    ]
  }'
```

### Get Order Details
```bash
curl "http://localhost:8000/orders/1"
```

### Update Order Status
```bash
curl -X PUT "http://localhost:8000/orders/1/status" \
  -H "Content-Type: application/json" \
  -d '{"status": "confirmed"}'
```

## 🧪 Testing

The test suite covers:

1. **Nested Model Creation**: Creating orders with customer and items
2. **Validation Testing**: Invalid emails, quantities, non-existent items
3. **Data Access**: Accessing nested customer and item data
4. **Computed Fields**: Testing total_items and preparation time
5. **Error Handling**: 404, 422, and 400 status codes
6. **Status Updates**: Order status transitions

Run tests with:
```bash
python test_api.py
```

## 🔧 Technical Implementation

### FastAPI Setup
- **Response models**: Separate models for different scenarios
- **Status codes**: Appropriate HTTP status codes (200, 201, 400, 404, 422)
- **Error handling**: Custom exception handlers
- **Validation**: Pydantic model validation

### Database Operations
- **In-memory storage**: Dictionary-based storage for simplicity
- **ID generation**: Automatic ID assignment
- **Data validation**: Business logic validation
- **Relationship handling**: Food item existence checks

### Response Models
- **FoodItemResponse**: For returning food items
- **OrderResponse**: For returning detailed orders
- **OrderSummaryResponse**: For listing orders
- **ErrorResponse**: For error messages

## 🎓 Learning Outcomes

After completing this project, you'll understand:

1. **Nested Model Design**: How to structure complex data with Pydantic
2. **Validation Strategies**: Cross-model validation techniques
3. **Computed Properties**: Using `@computed_field` for derived data
4. **API Design**: RESTful endpoints with proper status codes
5. **Error Handling**: Comprehensive error management
6. **Testing**: How to test nested model functionality

## 📚 Next Steps

This project provides a foundation for:
- **Database Integration**: Replace in-memory storage with SQLAlchemy
- **Authentication**: Add user authentication and authorization
- **Payment Processing**: Integrate payment gateways
- **Real-time Updates**: Add WebSocket support for order status
- **Advanced Validation**: More complex business rules
- **API Documentation**: Enhanced OpenAPI documentation 
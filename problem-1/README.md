# Food Menu Management System

A FastAPI-based REST API for managing restaurant menu items with comprehensive validation and business rules.

## Features

- **Complete CRUD Operations**: Create, Read, Update, Delete menu items
- **Advanced Validation**: Custom business rules and data validation
- **Category Filtering**: Get items by food category
- **Computed Properties**: Price categories and dietary information
- **In-Memory Database**: Simple dictionary-based storage
- **Comprehensive Testing**: All test cases from the PRD included

## Project Structure

```
problem-1/
├── main.py              # FastAPI application
├── models.py            # Pydantic models and validation
├── database.py          # In-memory database operations
├── test_api.py          # Comprehensive test suite
├── requirements.txt     # Python dependencies
├── README.md           # This file
└── prd.md             # Product requirements document
```

## Installation

1. **Clone or navigate to the project directory:**
   ```bash
   cd problem-1
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   python main.py
   ```

   Or using uvicorn directly:
   ```bash
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

4. **Access the API:**
   - API Documentation: http://localhost:8000/docs
   - Alternative Docs: http://localhost:8000/redoc
   - Root endpoint: http://localhost:8000/

## API Endpoints

### Core Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | API information and available endpoints |
| `GET` | `/menu` | Get all menu items |
| `GET` | `/menu/{item_id}` | Get specific menu item |
| `POST` | `/menu` | Add new menu item |
| `PUT` | `/menu/{item_id}` | Update existing menu item |
| `DELETE` | `/menu/{item_id}` | Remove menu item |
| `GET` | `/menu/category/{category}` | Get items by category |

### Food Categories

- `appetizer` - Appetizers and starters
- `main_course` - Main dishes
- `dessert` - Desserts and sweets
- `beverage` - Drinks and beverages
- `side_dish` - Side dishes and accompaniments

## Data Model

### FoodItem Fields

| Field | Type | Validation | Description |
|-------|------|------------|-------------|
| `id` | Integer | Auto-generated | Unique identifier |
| `name` | String | 3-100 chars, letters only | Item name |
| `description` | String | 10-500 chars | Item description |
| `category` | FoodCategory | Required enum | Food category |
| `price` | Decimal | $1.00-$100.00, 2 decimal places | Item price |
| `is_available` | Boolean | Default True | Availability status |
| `preparation_time` | Integer | 1-120 minutes | Prep time in minutes |
| `ingredients` | List[String] | At least 1 item | List of ingredients |
| `calories` | Optional[Integer] | Positive if provided | Calorie count |
| `is_vegetarian` | Boolean | Default False | Vegetarian flag |
| `is_spicy` | Boolean | Default False | Spicy flag |

### Computed Properties

- **`price_category`**: "Budget" (<$10), "Mid-range" ($10-25), "Premium" (>$25)
- **`dietary_info`**: List of dietary tags like ["Vegetarian", "Spicy"]

## Business Rules & Validation

### Name Validation
- Must contain only letters and spaces
- No numbers or special characters allowed

### Price Validation
- Must be between $1.00 and $100.00
- Maximum 2 decimal places

### Category-Specific Rules
- **Desserts & Beverages**: Cannot be marked as spicy
- **Beverages**: Preparation time must be ≤ 10 minutes

### Dietary Rules
- **Vegetarian Items**: If calories provided, must be < 800

### Required Fields
- All fields are required except `calories`
- `ingredients` list must contain at least 1 item

## Usage Examples

### Create a New Menu Item

```bash
curl -X POST "http://localhost:8000/menu" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Margherita Pizza",
    "description": "Classic Italian pizza with tomato sauce and mozzarella",
    "category": "main_course",
    "price": "18.99",
    "preparation_time": 25,
    "ingredients": ["pizza dough", "tomato sauce", "mozzarella cheese"],
    "calories": 285,
    "is_vegetarian": true,
    "is_spicy": false
  }'
```

### Get All Menu Items

```bash
curl -X GET "http://localhost:8000/menu"
```

### Get Items by Category

```bash
curl -X GET "http://localhost:8000/menu/category/main_course"
```

### Update a Menu Item

```bash
curl -X PUT "http://localhost:8000/menu/1" \
  -H "Content-Type: application/json" \
  -d '{
    "price": "20.99",
    "description": "Updated description"
  }'
```

### Delete a Menu Item

```bash
curl -X DELETE "http://localhost:8000/menu/1"
```

## Testing

Run the comprehensive test suite:

```bash
python test_api.py
```

The test suite covers all validation cases from the PRD:

1. **Valid Data**: Creating a Margherita Pizza with all valid information
2. **Invalid Price**: Testing price $0.50 (should fail)
3. **Invalid Category**: Marking a beverage as spicy (should fail)
4. **Missing Ingredients**: Empty ingredients list (should fail)
5. **Invalid Name**: Name "Pizza123!" (should fail)
6. **Vegetarian Calories**: High-calorie vegetarian items (should fail)
7. **Beverage Prep Time**: Long preparation time for beverages (should fail)

## Sample Data

The application comes pre-loaded with sample menu items:

- Margherita Pizza (Main Course)
- Chicken Caesar Salad (Main Course)
- Chocolate Lava Cake (Dessert)
- Iced Latte (Beverage)
- Spicy Buffalo Wings (Appetizer)

## Error Handling

The API provides detailed error messages for validation failures:

- **400 Bad Request**: Validation errors with specific error messages
- **404 Not Found**: Item not found when accessing by ID
- **422 Unprocessable Entity**: Pydantic validation errors

## API Documentation

Once the server is running, visit:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

These provide interactive documentation where you can test all endpoints directly.

## Development

### Adding New Validation Rules

To add new validation rules, modify the validators in `models.py`:

```python
@validator('field_name')
def validate_field_name(cls, v, values):
    # Your validation logic here
    return v
```

### Extending the API

To add new endpoints, modify `main.py`:

```python
@app.get("/new-endpoint")
async def new_endpoint():
    return {"message": "New endpoint"}
```

## Dependencies

- **FastAPI**: Modern web framework for building APIs
- **Pydantic**: Data validation using Python type annotations
- **Uvicorn**: ASGI server for running FastAPI applications
- **Python-multipart**: For handling form data

## License

This project is created for educational purposes as part of the Pydantic + Database problem set. 
from enum import Enum
from typing import List, Optional
from decimal import Decimal
from datetime import datetime
from pydantic import BaseModel, Field, validator, computed_field
import re


class FoodCategory(str, Enum):
    APPETIZER = "appetizer"
    MAIN_COURSE = "main_course"
    DESSERT = "dessert"
    BEVERAGE = "beverage"
    SIDE_DISH = "side_dish"


class OrderStatus(str, Enum):
    PENDING = "pending"
    CONFIRMED = "confirmed"
    PREPARING = "preparing"
    READY = "ready"
    DELIVERED = "delivered"
    CANCELLED = "cancelled"


class FoodItem(BaseModel):
    id: Optional[int] = None
    name: str = Field(..., min_length=3, max_length=100)
    description: str = Field(..., min_length=10, max_length=500)
    category: FoodCategory
    price: Decimal = Field(..., gt=0, le=100, decimal_places=2)
    is_available: bool = True
    preparation_time: int = Field(..., ge=1, le=120)
    ingredients: List[str] = Field(..., min_items=1)
    calories: Optional[int] = Field(None, gt=0)
    is_vegetarian: bool = False
    is_spicy: bool = False

    @validator('name')
    def validate_name(cls, v):
        if not re.match(r'^[A-Za-z\s]+$', v):
            raise ValueError('Name should only contain letters and spaces')
        return v

    @validator('price')
    def validate_price_range(cls, v):
        if v < 1 or v > 100:
            raise ValueError('Price should be between $1.00 and $100.00')
        return v

    @validator('is_spicy')
    def validate_spicy_for_category(cls, v, values):
        if 'category' in values:
            if values['category'] in [FoodCategory.DESSERT, FoodCategory.BEVERAGE] and v:
                raise ValueError('Desserts and beverages cannot be marked as spicy')
        return v

    @validator('calories')
    def validate_vegetarian_calories(cls, v, values):
        if v is not None and 'is_vegetarian' in values:
            if values['is_vegetarian'] and v >= 800:
                raise ValueError('Vegetarian items should have calories < 800')
        return v

    @validator('preparation_time')
    def validate_beverage_prep_time(cls, v, values):
        if 'category' in values:
            if values['category'] == FoodCategory.BEVERAGE and v > 10:
                raise ValueError('Preparation time for beverages should be ≤ 10 minutes')
        return v

    @computed_field
    @property
    def price_category(self) -> str:
        if self.price < 10:
            return "Budget"
        elif self.price <= 25:
            return "Mid-range"
        else:
            return "Premium"

    @computed_field
    @property
    def dietary_info(self) -> List[str]:
        info = []
        if self.is_vegetarian:
            info.append("Vegetarian")
        if self.is_spicy:
            info.append("Spicy")
        return info


class Customer(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    email: str = Field(..., regex=r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$')
    phone: str = Field(..., min_length=10, max_length=15)
    address: Optional[str] = Field(None, max_length=200)

    @validator('name')
    def validate_name(cls, v):
        if not re.match(r'^[A-Za-z\s]+$', v):
            raise ValueError('Name should only contain letters and spaces')
        return v

    @validator('phone')
    def validate_phone(cls, v):
        if not re.match(r'^[\d\-\+\(\)\s]+$', v):
            raise ValueError('Phone should only contain digits, spaces, and common symbols')
        return v


class OrderItem(BaseModel):
    food_item_id: int = Field(..., gt=0)
    quantity: int = Field(..., gt=0, le=20)
    special_instructions: Optional[str] = Field(None, max_length=200)

    @validator('quantity')
    def validate_quantity(cls, v):
        if v <= 0:
            raise ValueError('Quantity must be greater than 0')
        if v > 20:
            raise ValueError('Quantity cannot exceed 20 items')
        return v


class Order(BaseModel):
    id: Optional[int] = None
    customer: Customer
    items: List[OrderItem] = Field(..., min_items=1)
    status: OrderStatus = OrderStatus.PENDING
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    @validator('items')
    def validate_items(cls, v):
        if not v:
            raise ValueError('Order must contain at least one item')
        return v

    @computed_field
    @property
    def total_items(self) -> int:
        return sum(item.quantity for item in self.items)

    @computed_field
    @property
    def estimated_preparation_time(self) -> int:
        # This would be calculated based on the actual food items
        # For now, return a simple calculation
        return sum(item.quantity * 10 for item in self.items)  # 10 minutes per item


class OrderCreate(BaseModel):
    customer: Customer
    items: List[OrderItem] = Field(..., min_items=1)

    @validator('items')
    def validate_items(cls, v):
        if not v:
            raise ValueError('Order must contain at least one item')
        return v


class OrderStatusUpdate(BaseModel):
    status: OrderStatus


# Response Models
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
    price_category: str
    dietary_info: List[str]


class OrderItemResponse(BaseModel):
    food_item_id: int
    quantity: int
    special_instructions: Optional[str]
    item_name: Optional[str] = None
    item_price: Optional[Decimal] = None


class OrderResponse(BaseModel):
    id: int
    customer: Customer
    items: List[OrderItemResponse]
    status: OrderStatus
    created_at: datetime
    updated_at: datetime
    total_items: int
    estimated_preparation_time: int


class OrderSummaryResponse(BaseModel):
    id: int
    customer_name: str
    customer_email: str
    status: OrderStatus
    total_items: int
    created_at: datetime


class ErrorResponse(BaseModel):
    detail: str
    error_code: Optional[str] = None
    timestamp: Optional[datetime] = None 
from enum import Enum
from typing import List, Optional
from decimal import Decimal
from pydantic import BaseModel, Field, validator, computed_field
import re


class FoodCategory(str, Enum):
    APPETIZER = "appetizer"
    MAIN_COURSE = "main_course"
    DESSERT = "dessert"
    BEVERAGE = "beverage"
    SIDE_DISH = "side_dish"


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


class FoodItemCreate(BaseModel):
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


class FoodItemUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=3, max_length=100)
    description: Optional[str] = Field(None, min_length=10, max_length=500)
    category: Optional[FoodCategory] = None
    price: Optional[Decimal] = Field(None, gt=0, le=100, decimal_places=2)
    is_available: Optional[bool] = None
    preparation_time: Optional[int] = Field(None, ge=1, le=120)
    ingredients: Optional[List[str]] = Field(None, min_items=1)
    calories: Optional[int] = Field(None, gt=0)
    is_vegetarian: Optional[bool] = None
    is_spicy: Optional[bool] = None

    @validator('name')
    def validate_name(cls, v):
        if v is not None and not re.match(r'^[A-Za-z\s]+$', v):
            raise ValueError('Name should only contain letters and spaces')
        return v

    @validator('price')
    def validate_price_range(cls, v):
        if v is not None and (v < 1 or v > 100):
            raise ValueError('Price should be between $1.00 and $100.00')
        return v 
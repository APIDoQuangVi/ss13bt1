from pydantic import BaseModel, Field, ConfigDict, field_validator
from typing import Optional, Any, Literal
from datetime import datetime


class MenuItemCreate(BaseModel):
    dish_code: str = Field(..., min_length=1, max_length=50)
    dish_name: str = Field(..., min_length=1, max_length=100)
    calorie_count: int = Field(..., gt=0)
    price: float = Field(..., gt=0)
    status: Literal["AVAILABLE", "OUT_OF_STOCK"] = "AVAILABLE"

    @field_validator("dish_name")
    @classmethod
    def validate_name(cls, value):
        if value.strip() == "":
            raise ValueError("dish_name cannot be empty")
        return value


class MenuItemUpdate(BaseModel):
    dish_code: Optional[str] = Field(None, min_length=1, max_length=50)
    dish_name: Optional[str] = Field(None, min_length=1, max_length=100)
    calorie_count: Optional[int] = Field(None, gt=0)
    price: Optional[float] = Field(None, gt=0)
    status: Optional[Literal["AVAILABLE", "OUT_OF_STOCK"]] = None

    @field_validator("dish_name")
    @classmethod
    def validate_name(cls, value):
        if value is not None and value.strip() == "":
            raise ValueError("dish_name cannot be empty")
        return value


class MenuItemResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    dish_code: str
    dish_name: str
    calorie_count: int
    price: float
    status: str


class APIResponse(BaseModel):
    statusCode: int
    message: str
    error: Optional[str] = None
    data: Optional[Any] = None
    path: str
    timestamp: datetime
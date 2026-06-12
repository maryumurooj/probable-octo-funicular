from pydantic import BaseModel, Field
from typing import Optional

class ItemBase(BaseModel):
    name: str = Field(..., example="Gaming Laptop")
    description: str = Field(..., example="High performance gaming laptop")
    price: float = Field(..., gt=0, example=1200.00)

class ItemCreate(ItemBase):
    pass

class ItemUpdate(ItemBase):
    name: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = None

class ItemResponse(ItemBase):
    id: int

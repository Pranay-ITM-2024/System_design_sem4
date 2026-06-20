from pydantic import BaseModel
from typing import List, Optional
from enum import Enum

class OrderStatus(str, Enum):
    PENDING = "PENDING"
    ACCEPTED = "ACCEPTED"
    PREPARING = "PREPARING"
    READY_FOR_PICKUP = "READY_FOR_PICKUP"
    OUT_FOR_DELIVERY = "OUT_FOR_DELIVERY"
    DELIVERED = "DELIVERED"
    CANCELLED = "CANCELLED"

class MenuItem(BaseModel):
    id: int
    name: str
    price: float
    description: str

class Restaurant(BaseModel):
    id: int
    name: str
    location: str
    menu: List[MenuItem]

class OrderRequest(BaseModel):
    user_id: int
    restaurant_id: int
    item_ids: List[int]

class OrderResponse(BaseModel):
    order_id: int
    user_id: int
    restaurant_id: int
    status: OrderStatus
    total_amount: float
    
class DeliveryPartner(BaseModel):
    id: int
    name: str
    location: str
    is_available: bool

from datetime import datetime
from enum import Enum

from pydantic import BaseModel, ConfigDict, Field

from orderbridge.utils import auto_increment, timestamp


class OrderStatus(Enum):
    NEW = "NEW"
    PROCESSING = "PROCESSING"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"


class OrderIn(BaseModel):
    customer_id: int = Field(gt=0)
    product_id: int = Field(gt=0)
    quantity: int = Field(ge=1, le=100)


class Modifiable(BaseModel):
    model_config = ConfigDict(extra="forbid")
    status: OrderStatus = OrderStatus.NEW


class OrderOut(OrderIn, Modifiable):
    order_id: int = Field(default_factory=auto_increment)
    created_at: datetime = Field(default_factory=timestamp)


class Order(OrderOut):
    note: str = Field(default="Internal object")

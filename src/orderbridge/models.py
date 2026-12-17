from datetime import datetime
from enum import Enum

from pydantic import BaseModel, ConfigDict, Field

from orderbridge.utils import timestamp


class OrderStatus(Enum):
    NEW = "NEW"
    PROCESSING = "PROCESSING"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"


class OrderBase(BaseModel):
    customer_id: int = Field(gt=0)
    product_id: int = Field(gt=0)
    quantity: int = Field(ge=1, le=100)


class OrderCreate(OrderBase):
    pass


class OrderFieldsUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")
    status: OrderStatus


class Order(OrderBase):
    order_id: int
    created_at: datetime = Field(default_factory=timestamp)
    status: OrderStatus = OrderStatus.NEW



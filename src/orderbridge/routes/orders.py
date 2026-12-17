from typing import Annotated

from fastapi import APIRouter, Query

from orderbridge import service
from orderbridge import exceptions as ex
from orderbridge.models import OrderFieldsUpdate, OrderCreate, Order, OrderStatus

router = APIRouter(prefix="/orders")


@router.post("", response_model=Order, status_code=201)
def create_order(order: OrderCreate):
    order = service.create_order(order)
    return order


@router.get("", response_model=list[Order], status_code=200)
def read_orders(
    status: Annotated[OrderStatus | None, Query()] = None,
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
):
    return service.get_orders(limit, status)


@router.get("/{order_id}", response_model=Order, status_code=200)
def get_order(order_id: int):
    try:
        found = service.get_order_by_id(order_id)
    except ex.OrderNotFound as e:
        raise ex.NotFound(str(e))
    return found


@router.patch("/{order_id}/status", status_code=204)
def update_status(order_id: int, order_updates: OrderFieldsUpdate):
    try:
        service.update_status(order_id, order_updates)
    except ex.StatusTransitionError as e:
        raise ex.UpdateStatusConflict(str(e))

"""
persistence layer
"""

from typing import Annotated, Any

from fastapi import Depends

from orderbridge.models import Order, OrderOut

db_table_orders = {}


def get_store() -> Any:
    print("Store opened")
    try:
        yield db_table_orders
    finally:
        print("Store closed")


type Orders = Annotated[dict, Depends(get_store)]


def save_order(order: Order, store: Orders) -> None:
    store[order.order_id] = order.model_dump()


def get_order(order_id: int, store: Orders) -> Order:
    return Order(**store[order_id])


def get_all_orders(store: Orders) -> list[Order]:
    return [Order(**order) for order in store.values()]


def update_order(order: OrderOut, store: Orders) -> None:
    save_order(Order(**order.model_dump()), store)

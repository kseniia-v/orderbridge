"""
persistence layer
"""

from orderbridge.models import Order

db_table_orders = {}



def save_order(order: Order) -> None:
    db_table_orders[order.order_id] = order.model_dump()


def get_order(order_id: int) -> Order:
    return Order(**db_table_orders[order_id])


def get_all_orders(limit:int=None) -> list[Order]:
    if limit is not None:
        return [Order(**order) for order in db_table_orders.values()][:limit]
    else:
        return [Order(**order) for order in db_table_orders.values()]


def update_order(order: Order) -> None:
    save_order(Order(**order.model_dump()))

"""
business logic layer
"""

from orderbridge import storage as db
from orderbridge.exceptions import ConflictRequestBody, NotFound
from orderbridge.models import Modifiable, Order, OrderIn, OrderStatus


def create_order(order: OrderIn, store: db.Orders) -> None:
    order = Order(**order.model_dump())
    db.save_order(order, store)


def get_order_or_404(order_id: int, store: db.Orders) -> Order:
    try:
        return db.get_order(order_id, store)
    except KeyError:
        raise NotFound("Order not found")


def get_orders(store: db.Orders, status: OrderStatus = None) -> list[Order]:
    if status is None:
        return db.get_all_orders(store)
    else:
        return get_orders_by_status(status, store)


def get_orders_by_status(status: OrderStatus, store: db.Orders) -> list[Order]:
    result = []
    for order in db.get_all_orders(store):
        if order.status == status:
            result.append(order)
    return result


def update_status(order_id: int, order_updates: Modifiable, store: db.Orders) -> None:
    update_data = order_updates.model_dump(exclude_unset=True)
    order = get_order_or_404(order_id, store)
    current_status = order.status
    if (
        current_status == OrderStatus.NEW
        and update_data["status"] == OrderStatus.PROCESSING
        or (
            current_status == OrderStatus.PROCESSING
            and (
                update_data["status"] == OrderStatus.COMPLETED
                or update_data["status"] == OrderStatus.FAILED
            )
        )
    ):
        updated_order = order.model_copy(update=update_data)
        db.update_order(updated_order, store)
    else:
        raise ConflictRequestBody("Unacceptable status change")

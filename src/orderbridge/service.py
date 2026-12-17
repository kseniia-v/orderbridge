"""
business logic layer
"""

from orderbridge import storage as db
from orderbridge.exceptions import OrderNotFound, StatusTransitionError
from orderbridge.models import Order, OrderCreate, OrderFieldsUpdate, OrderStatus
from orderbridge.utils import auto_increment


def create_order(order_data: OrderCreate) -> Order:
    order_id = auto_increment()
    order = Order(**order_data.model_dump(), order_id=order_id)
    db.save_order(order)
    return order


def get_order_by_id(order_id: int) -> Order:
    try:
        return db.get_order(order_id)
    except KeyError:
        raise OrderNotFound(f"Order {order_id} not found")


def get_orders(limit: int, status: OrderStatus = None) -> list[Order]:
    if status is None:
        return db.get_all_orders(limit)
    else:
        return get_orders_by_status(status)[:limit]


def get_orders_by_status(status: OrderStatus) -> list[Order]:
    return [order for order in db.get_all_orders() if order.status == status]


def update_status(order_id: int, order_updates: OrderFieldsUpdate) -> None:
    allowed_transition = {
        OrderStatus.NEW: [OrderStatus.PROCESSING],
        OrderStatus.PROCESSING: [OrderStatus.COMPLETED, OrderStatus.FAILED],
    }
    update_data = order_updates.model_dump(exclude_unset=True)
    order = get_order_by_id(order_id)
    current_status = order.status

    try:
        allowed_statuses = allowed_transition[current_status]
    except KeyError:
        raise StatusTransitionError(f"Cannot change status from {current_status.value}")
    if update_data["status"] not in allowed_statuses:
        raise StatusTransitionError(f"Cannot change status from {current_status.value} to {update_data['status'].value}")
    updated_order = order.model_copy(update=update_data)
    db.update_order(updated_order)



"""
http / router layer
"""

from typing import Annotated

from fastapi import FastAPI, Query

from orderbridge import service
from orderbridge.models import Modifiable, OrderIn, OrderOut, OrderStatus
from orderbridge.storage import Orders as Db

app = FastAPI()


@app.post("/orders", response_model=OrderOut, status_code=201)
def create_order(order: OrderIn, store: Db):
    service.create_order(order, store)
    return order


@app.get("/orders", response_model=list[OrderOut], status_code=200)
def read_orders(
    store: Db,
    status: Annotated[OrderStatus | None, Query()] = None,
    limit: Annotated[int | None, Query(ge=1, le=100)] = 20,
):
    return service.get_orders(store, status)[:limit]


@app.get("/orders/{order_id}", response_model=OrderOut, status_code=200)
def get_order(order_id: int, store: Db):
    return service.get_order_or_404(order_id, store)


@app.patch("/orders/{order_id}/status", status_code=200)
def update_status(order_id: int, store: Db, order_updates: Modifiable):
    service.update_status(order_id, order_updates, store)

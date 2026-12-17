from fastapi import FastAPI

from orderbridge.routes import orders

app = FastAPI()
app.include_router(orders.router)
from fastapi import FastAPI, HTTPException
from typing import List
from .models import Restaurant, OrderRequest, OrderResponse, OrderStatus
from .database import restaurants_db, orders_db
from .services import OrderService, DeliveryService

app = FastAPI(title="ShopFood API", description="Online Food Delivery Platform API")

@app.get("/")
def read_root():
    return {"message": "Welcome to ShopFood API"}

@app.get("/restaurants", response_model=List[Restaurant])
def get_restaurants():
    return list(restaurants_db.values())

@app.post("/orders", response_model=OrderResponse)
def place_order(request: OrderRequest):
    try:
        order = OrderService.place_order(request)
        # Simulate asynchronous processing of order assignment
        OrderService.update_order_status(order.order_id, OrderStatus.ACCEPTED)
        partner = DeliveryService.assign_partner(order.order_id)
        if partner:
            OrderService.update_order_status(order.order_id, OrderStatus.PREPARING)
        return order
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/orders/{order_id}", response_model=OrderResponse)
def get_order_status(order_id: int):
    if order_id in orders_db:
        return orders_db[order_id]
    raise HTTPException(status_code=404, detail="Order not found")

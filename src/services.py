from .models import OrderRequest, OrderResponse, OrderStatus
from .database import restaurants_db, users_db, delivery_partners_db, orders_db

class OrderService:
    order_counter = 1

    @classmethod
    def place_order(cls, request: OrderRequest) -> OrderResponse:
        if request.restaurant_id not in restaurants_db:
            raise ValueError("Restaurant not found")
        
        restaurant = restaurants_db[request.restaurant_id]
        total_amount = sum(item.price for item in restaurant.menu if item.id in request.item_ids)
        
        order_id = cls.order_counter
        cls.order_counter += 1
        
        response = OrderResponse(
            order_id=order_id,
            user_id=request.user_id,
            restaurant_id=request.restaurant_id,
            status=OrderStatus.PENDING,
            total_amount=total_amount
        )
        orders_db[order_id] = response
        return response

    @classmethod
    def update_order_status(cls, order_id: int, status: OrderStatus):
        if order_id in orders_db:
            orders_db[order_id].status = status
            return orders_db[order_id]
        raise ValueError("Order not found")

class DeliveryService:
    @classmethod
    def assign_partner(cls, order_id: int):
        # Simplistic allocation: assign first available partner
        for partner_id, partner in delivery_partners_db.items():
            if partner.is_available:
                partner.is_available = False
                return partner
        return None

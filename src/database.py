from .models import Restaurant, MenuItem, DeliveryPartner

# Simulating an in-memory database for demonstration purposes
restaurants_db = {
    1: Restaurant(
        id=1, name="Spicy Kitchen", location="Downtown", 
        menu=[MenuItem(id=101, name="Burger", price=5.99, description="Cheese Burger"),
              MenuItem(id=102, name="Fries", price=2.99, description="Crispy Fries")]
    )
}

users_db = {
    1: {"id": 1, "name": "Alice", "address": "Uptown"}
}

delivery_partners_db = {
    1: DeliveryPartner(id=1, name="John Doe", location="Downtown", is_available=True),
    2: DeliveryPartner(id=2, name="Jane Smith", location="Uptown", is_available=True)
}

orders_db = {}

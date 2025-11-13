import os
import sys
from werkzeug.security import generate_password_hash
from datetime import datetime, timedelta
import random

# Add the project directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import app, db
from models.user import User
from models.restaurant import Restaurant
from models.menu_item import MenuItem
from models.order import Order
from models.order_item import OrderItem

def create_sample_menu_items():
    print("Creating sample menu items...")
    user = User.query.filter_by(email="restaurant@example.com").first()
    if not user:
        user = User(name="Restaurant Owner", email="restaurant@example.com", password=generate_password_hash("password"), role="restaurant")
        db.session.add(user)
        db.session.commit()

    restaurant = Restaurant.query.first()
    if not restaurant:
        restaurant = Restaurant(owner_id=user.id, name="SwiftServe Restaurant", address="123 Main St", phone_number="555-1234", email="info@swiftserve.com", description="A place for delicious food.", image_url="https://example.com/restaurant.jpg")
        db.session.add(restaurant)
        db.session.commit()

    menu_items_data = [
        {"name": "Burger", "description": "Classic beef burger with cheese and fries", "price": 12.99},
        {"name": "Pizza", "description": "Pepperoni pizza with a thin crust", "price": 15.50},
        {"name": "Salad", "description": "Fresh garden salad with vinaigrette", "price": 8.75},
        {"name": "Coke", "description": "Refreshing Coca-Cola", "price": 2.50},
        {"name": "Cheesecake", "description": "Creamy New York style cheesecake", "price": 6.00},
    ]

    for item_data in menu_items_data:
        item = MenuItem(restaurant_id=restaurant.id, **item_data)
        db.session.add(item)
    db.session.commit()
    print("Sample menu items created successfully!")

def create_sample_orders():
    print("Creating sample orders...")
    customer = User.query.filter_by(email="customer@example.com").first()
    if not customer:
        customer = User(name="Sample Customer", email="customer@example.com", password=generate_password_hash("password"), role="customer")
        db.session.add(customer)
        db.session.commit()

    restaurant = Restaurant.query.first()
    if not restaurant:
        print("No restaurant found, cannot create orders.")
        return

    menu_item = MenuItem.query.filter_by(restaurant_id=restaurant.id).first()
    if not menu_item:
        print("No menu item found, cannot create orders.")
        return

    # Create an order with 'ready_for_pickup' status
    order = Order(
        customer_id=customer.id,
        restaurant_id=restaurant.id,
        total_amount=menu_item.price,
        status="ready_for_pickup",
        timestamp=datetime.now()
    )
    db.session.add(order)
    db.session.commit()

    order_item = OrderItem(
        order_id=order.id,
        menu_item_id=menu_item.id,
        quantity=1,
        price_at_order=menu_item.price
    )
    db.session.add(order_item)
    db.session.commit()
    print("Sample order with 'ready_for_pickup' status created successfully!")

def main():
    with app.app_context():
        print("Creating database tables...")
        db.drop_all()
        db.create_all()
        print("Database tables created successfully!")
        
        # create_sample_menu_items()
        # create_sample_orders()
        
        print("\nDatabase initialization completed!")

if __name__ == '__main__':
    main()
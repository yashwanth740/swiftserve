from extensions import db
from datetime import datetime

class Order(db.Model):
    __tablename__ = 'orders'
    
    id = db.Column(db.Integer, primary_key=True)
    customer_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    restaurant_id = db.Column(db.Integer, db.ForeignKey('restaurants.id'), nullable=False)
    agent_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    status = db.Column(db.String(50), default='pending')  # pending, accepted, preparing, ready_for_pickup, picked_up, delivered, cancelled
    total_amount = db.Column(db.Float, nullable=True)
    delivery_address = db.Column(db.Text, nullable=True)
    special_instructions = db.Column(db.Text, nullable=True)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    order_items = db.relationship('OrderItem', backref='order', lazy=True, cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<Order {self.id} - {self.status}>'
    
    def get_status_display(self):
        status_map = {
            'pending': 'Pending',
            'accepted': 'Accepted',
            'preparing': 'Preparing',
            'ready_for_pickup': 'Ready for Pickup',
            'picked_up': 'Picked Up',
            'in_transit': 'In Transit',
            'arrived': 'Arrived',
            'delivered': 'Delivered',
            'cancelled': 'Cancelled'
        }
        return status_map.get(self.status, self.status)
    
    def calculate_total(self):
        total = 0
        for item in self.order_items:
            total += item.quantity * item.menu_item.price
        return total
    
    def to_dict(self):
        return {
            'id': self.id,
            'status': self.status,
            'status_display': self.get_status_display(),
            'total_amount': self.calculate_total(),
            'timestamp': self.timestamp.isoformat(),
            'customer_name': self.customer.name,
            'restaurant_name': self.restaurant.name,
            'delivery_agent_name': self.delivery_agent.name if self.delivery_agent else None,
            'items': [item.to_dict() for item in self.order_items]
        }
from flask_login import UserMixin
from extensions import db

class User(UserMixin, db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    role = db.Column(db.String(20), nullable=False)  # customer, restaurant, delivery_agent
    is_available = db.Column(db.Boolean, default=False) # New field for delivery agent availability
    latitude = db.Column(db.Float, nullable=True)
    longitude = db.Column(db.Float, nullable=True)
    created_at = db.Column(db.DateTime, default=db.func.current_timestamp())
    
    # Relationships
    restaurant = db.relationship('Restaurant', backref='owner', lazy=True, uselist=False)
    customer_orders = db.relationship('Order', foreign_keys='Order.customer_id', backref='customer', lazy=True)
    delivered_orders = db.relationship('Order', foreign_keys='Order.agent_id', backref='delivery_agent', lazy=True)
    
    def __repr__(self):
        return f'<User {self.name} ({self.role})>'
    
    def get_id(self):
        return str(self.id)
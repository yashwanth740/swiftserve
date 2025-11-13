from extensions import db

class OrderItem(db.Model):
    __tablename__ = 'order_items'
    
    id = db.Column(db.Integer, primary_key=True)
    order_id = db.Column(db.Integer, db.ForeignKey('orders.id'), nullable=False)
    menu_item_id = db.Column(db.Integer, db.ForeignKey('menu_items.id'), nullable=False)
    quantity = db.Column(db.Integer, nullable=False, default=1)
    price_at_order = db.Column(db.Float, nullable=True)  # Price snapshot at time of order
    special_instructions = db.Column(db.Text, nullable=True)
    
    def __repr__(self):
        return f'<OrderItem {self.order_id} - {self.menu_item.name} x{self.quantity}>'
    
    def to_dict(self):
        return {
            'id': self.id,
            'menu_item': self.menu_item.to_dict(),
            'quantity': self.quantity,
            'price_at_order': self.price_at_order or self.menu_item.price,
            'subtotal': self.quantity * (self.price_at_order or self.menu_item.price),
            'special_instructions': self.special_instructions
        }
"""
=========================================================
BlinkMart

Order Item Model

Purpose:
Store all products belonging to an order.
=========================================================
"""

# Import Database
from models.user import db


class OrderItem(db.Model):
    """
    Order Item Model
    """

    __tablename__ = "order_items"

    # Primary Key
    id = db.Column(
        db.Integer,
        primary_key=True
    )

    # Order ID
    order_id = db.Column(
        db.Integer,
        db.ForeignKey("orders.id"),
        nullable=False
    )

    # Product ID
    product_id = db.Column(
        db.Integer,
        db.ForeignKey("product.id"),
        nullable=False
    )

    # Quantity
    quantity = db.Column(
        db.Integer,
        nullable=False
    )

    # Product Price
    price = db.Column(
        db.Float,
        nullable=False
    )

    # Relationships
    order = db.relationship(
        "Order",
        backref="items"
    )

    product = db.relationship(
        "Product",
        backref="order_items"
    )

    def __repr__(self):

        return f"<OrderItem {self.id}>"
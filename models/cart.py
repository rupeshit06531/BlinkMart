"""
=========================================================
BlinkMart

Cart Model

Purpose:
Store products added to the shopping cart.
=========================================================
"""

from models.user import db


class Cart(db.Model):
    """
    Shopping Cart Model
    """

    __tablename__ = "cart"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    # User ID
    user_id = db.Column(
        db.Integer,
        db.ForeignKey("user.id"),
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
        default=1
    )

    # Relationship
    user = db.relationship(
        "User",
        backref="cart_items"
    )

    product = db.relationship(
        "Product",
        backref="cart_items"
    )
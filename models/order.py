"""
=========================================================
BlinkMart

Order Model

Purpose:
Store customer order information.
=========================================================
"""

# Import Database
from models.user import db


class Order(db.Model):
    """
    Customer Order Model
    """

    __tablename__ = "orders"

    # Primary Key
    id = db.Column(
        db.Integer,
        primary_key=True
    )

    # Customer ID
    user_id = db.Column(
        db.Integer,
        db.ForeignKey("user.id"),
        nullable=False
    )

    # Total Amount
    total_amount = db.Column(
        db.Float,
        nullable=False
    )

    # Order Status
    status = db.Column(
        db.String(50),
        default="Pending"
    )

    # Order Date
    created_at = db.Column(
        db.DateTime,
        server_default=db.func.now()
    )

    # Relationship
    user = db.relationship(
        "User",
        backref="orders"
    )

    def __repr__(self):

        return f"<Order {self.id}>"
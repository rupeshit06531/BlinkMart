"""
=========================================================
BlinkMart

Product Model

Purpose:
This model stores all product information.
=========================================================
"""

# Import Database
from models.user import db


class Product(db.Model):
    """
    Product Database Table
    """

    # Primary Key
    id = db.Column(
        db.Integer,
        primary_key=True
    )

    # Product Name
    name = db.Column(
        db.String(150),
        nullable=False
    )

    # Product Price
    price = db.Column(
        db.Float,
        nullable=False
    )

    # Available Stock
    stock = db.Column(
        db.Integer,
        default=0
    )

    # Product Image
    image = db.Column(
        db.String(255)
    )

    # Category ID
    category_id = db.Column(
        db.Integer,
        db.ForeignKey("category.id"),
        nullable=False
    )

    # Relationship
    category = db.relationship(
        "Category",
        backref="products"
    )

    def __repr__(self):

        return f"<Product {self.name}>"
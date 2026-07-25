"""
=========================================================
BlinkMart

Category Model

Purpose:
This model stores all product categories.
=========================================================
"""

# Import Database
from models.user import db


class Category(db.Model):
    """
    Category Database Table
    """

    # Primary Key
    id = db.Column(
        db.Integer,
        primary_key=True
    )

    # Category Name
    name = db.Column(
        db.String(100),
        unique=True,
        nullable=False
    )

    # Category Description
    description = db.Column(
        db.String(255)
    )

    def __repr__(self):
        return f"<Category {self.name}>"
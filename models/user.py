"""
=========================================================
BlinkMart

User Model

Purpose:
This file defines the User table used for
administrator and customer authentication.
=========================================================
"""

# Import SQLAlchemy
from flask_sqlalchemy import SQLAlchemy

# Create database object
db = SQLAlchemy()


class User(db.Model):
    """
    User database table.
    """

    # Primary Key
    id = db.Column(
        db.Integer,
        primary_key=True
    )

    # Full Name
    full_name = db.Column(
        db.String(100),
        nullable=False
    )

    # Email Address
    email = db.Column(
        db.String(120),
        unique=True,
        nullable=False
    )

    # Password
    password = db.Column(
        db.String(255),
        nullable=False
    )

    # User Role
    role = db.Column(
        db.String(20),
        default="customer"
    )
"""
=========================================================
BlinkMart

Customer Routes

Purpose:
This file manages customer pages.
=========================================================
"""

from flask import (
    Blueprint,
    render_template,
    session,
    redirect,
    url_for,
    flash
)

customer = Blueprint(
    "customer",
    __name__
)

# Import Product Model
from models.product import Product

# =========================================================
# Customer Home
# =========================================================

@customer.route("/home")
def home():
    """
    Display all available products.
    """

    # Check login
    if "user_id" not in session:

        flash(
            "Please login first.",
            "warning"
        )

        return redirect(
            url_for("auth.login")
        )

    # Retrieve products
    products = Product.query.order_by(
        Product.id.desc()
    ).all()

    return render_template(

        "customer/home.html",

        products=products

    )
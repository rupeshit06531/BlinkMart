"""
=========================================================
BlinkMart

Order Routes

Purpose:
Manage checkout and customer orders.
=========================================================
"""

from flask import (
    Blueprint,
    session,
    redirect,
    url_for,
    flash
)

from models.user import db
from models.cart import Cart
from models.order import Order
from models.order_item import OrderItem

order = Blueprint(
    "order",
    __name__
)

# =========================================================
# Checkout
# =========================================================

@order.route("/checkout")
def checkout():
    """
    Place customer order.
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

    user_id = session["user_id"]

    # Get cart items
    cart_items = Cart.query.filter_by(
        user_id=user_id
    ).all()

    # Empty cart
    if not cart_items:

        flash(
            "Your cart is empty.",
            "warning"
        )

        return redirect(
            url_for("cart.view_cart")
        )

    # Calculate total
    total = 0

    for item in cart_items:

        total += item.product.price * item.quantity

    # Create order
    new_order = Order(

        user_id=user_id,

        total_amount=total

    )

    db.session.add(new_order)

    db.session.commit()

    # Save ordered products
    for item in cart_items:

        order_item = OrderItem(

            order_id=new_order.id,

            product_id=item.product_id,

            quantity=item.quantity,

            price=item.product.price

        )

        db.session.add(order_item)

    db.session.commit()

    # Clear shopping cart
    for item in cart_items:

        db.session.delete(item)

    db.session.commit()

    flash(
    "Order placed successfully.",
    "success"
    )

    return redirect(
        url_for("customer.home")
    )

# =========================================================
# My Orders
# =========================================================

from flask import render_template


@order.route("/my-orders")
def my_orders():
    """
    Display customer orders.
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

    # Get customer orders
    orders = Order.query.filter_by(
        user_id=session["user_id"]
    ).order_by(
        Order.id.desc()
    ).all()

    return render_template(
        "order/my_orders.html",
        orders=orders
    )
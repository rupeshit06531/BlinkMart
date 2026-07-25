"""
=========================================================
BlinkMart

Cart Routes

Purpose:
Manage shopping cart operations.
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

from models.user import db
from models.cart import Cart

# Create Blueprint
cart = Blueprint(
    "cart",
    __name__
)


# =========================================================
# Add Product To Cart
# =========================================================

@cart.route("/add-to-cart/<int:product_id>")
def add_to_cart(product_id):
    """
    Add product to shopping cart.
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

    # Logged in user
    user_id = session["user_id"]

    # Check existing cart item
    cart_item = Cart.query.filter_by(
        user_id=user_id,
        product_id=product_id
    ).first()

    if cart_item:

        cart_item.quantity += 1

    else:

        new_item = Cart(

            user_id=user_id,

            product_id=product_id,

            quantity=1

        )

        db.session.add(new_item)

    db.session.commit()

    print("Cart Saved Successfully")

    flash(
        "Product added to cart.",
        "success"
    )

    return redirect(
        url_for("customer.home")
    )

# =========================================================
# View Shopping Cart
# =========================================================

from flask import render_template


@cart.route("/cart")
def view_cart():
    """
    Display all products in the shopping cart.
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

    # Get all cart items
    cart_items = Cart.query.filter_by(
        user_id=session["user_id"]
    ).all()

    # Calculate total amount
    total = 0

    for item in cart_items:

        total += item.product.price * item.quantity

    return render_template(

        "cart/cart.html",

        cart_items=cart_items,

        total=total

    )

# =========================================================
# Increase Quantity
# =========================================================

@cart.route("/increase-quantity/<int:id>")
def increase_quantity(id):
    """
    Increase product quantity in cart.
    """

    # Find cart item
    cart_item = Cart.query.get_or_404(id)

    # Increase quantity
    cart_item.quantity += 1

    db.session.commit()

    flash(
        "Quantity updated.",
        "success"
    )

    return redirect(
        url_for("cart.view_cart")
    )

# =========================================================
# Decrease Quantity
# =========================================================

@cart.route("/decrease-quantity/<int:id>")
def decrease_quantity(id):
    """
    Decrease product quantity in cart.
    """

    # Find cart item
    cart_item = Cart.query.get_or_404(id)

    # Decrease quantity
    if cart_item.quantity > 1:

        cart_item.quantity -= 1

        db.session.commit()

    flash(
        "Quantity updated.",
        "success"
    )

    return redirect(
        url_for("cart.view_cart")
    )

# =========================================================
# Remove Product
# =========================================================

@cart.route("/remove-from-cart/<int:id>")
def remove_from_cart(id):
    """
    Remove product from shopping cart.
    """

    # Find cart item
    cart_item = Cart.query.get_or_404(id)

    db.session.delete(cart_item)

    db.session.commit()

    flash(
        "Product removed from cart.",
        "success"
    )

    return redirect(
        url_for("cart.view_cart")
    )
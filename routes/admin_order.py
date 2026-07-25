"""
=========================================================
BlinkMart

Admin Order Routes

Purpose:
Manage customer orders by administrator.
=========================================================
"""

from flask import (
    Blueprint,
    render_template,
    request,
    session,
    redirect,
    url_for,
    flash
)

from models.user import db
from models.order import Order

admin_order = Blueprint(
    "admin_order",
    __name__
)


# =========================================================
# Order List
# =========================================================

@admin_order.route("/admin/orders")
def orders():
    """
    Display all customer orders.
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

    order_list = Order.query.order_by(
        Order.id.desc()
    ).all()

    return render_template(
        "admin/orders.html",
        orders=order_list
    )

# =========================================================
# Edit Order Status
# =========================================================

from flask import (
    request
)


@admin_order.route(
    "/admin/edit-order/<int:id>",
    methods=["GET", "POST"]
)
def edit_order(id):
    """
    Update customer order status.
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

    # Find order
    order = Order.query.get_or_404(id)

    # Save new status
    if request.method == "POST":

        order.status = request.form.get(
            "status"
        )

        db.session.commit()

        flash(
            "Order status updated successfully.",
            "success"
        )

        return redirect(
            url_for("admin_order.orders")
        )

    return render_template(
        "admin/edit_order.html",
        order=order
    )
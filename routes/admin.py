"""
=========================================================
BlinkMart

Administrator Routes

Purpose:
This file manages all administrator related
pages such as the dashboard.
=========================================================
"""

# Import Required Modules
from flask import (
    Blueprint,
    render_template,
    session,
    redirect,
    url_for,
    flash
)

# Create Administrator Blueprint
admin = Blueprint(
    "admin",
    __name__
)


# =========================================================
# Dashboard
# =========================================================

@admin.route("/dashboard")
def dashboard():
    """
    Display the administrator dashboard.
    """

    # Check whether user is logged in
    if "user_id" not in session:

        flash(
            "Please login first.",
            "warning"
        )

        return redirect(
            url_for("auth.login")
        )

    return render_template(
        "admin/dashboard.html"
    )
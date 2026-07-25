"""
=========================================================
BlinkMart

Authentication Routes

Purpose:
This file manages all authentication related
routes such as login, logout and registration.
=========================================================
"""

# Import Blueprint and Template Renderer
from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    session,
    flash
)

# Import Password Security Functions
from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)

# Import User Model and Database
from models.user import User, db


# Create Authentication Blueprint
auth = Blueprint(
    "auth",
    __name__
)


# =========================================================
# Login Page
# =========================================================

@auth.route("/")
def login():
    """
    Display the Login page.
    """

    return render_template(
        "auth/login.html"
    )


# =========================================================
# Create Default Administrator
# =========================================================

@auth.route("/create-admin")
def create_admin():
    """
    Create the default administrator account.
    """

    # Check whether the administrator already exists
    admin = User.query.filter_by(
        email="admin@blinkmart.com"
    ).first()

    if admin:

        return "Administrator already exists."

    # Create administrator account
    admin = User(

        full_name="Administrator",

        email="admin@blinkmart.com",

        password=generate_password_hash(
            "admin123"
        ),

        role="admin"

    )

    # Save administrator
    db.session.add(admin)

    db.session.commit()

    return "Administrator account created successfully."

@auth.route("/login", methods=["POST"])
def login_user():
    """
    Authenticate the user.
    """

    # Read form data
    email = request.form.get("email")
    password = request.form.get("password")

    # Find user by email
    user = User.query.filter_by(
        email=email
    ).first()

    # Validate user
    if user and check_password_hash(
        user.password,
        password
    ):

        # Store user session
        session["user_id"] = user.id

        session["user_name"] = user.full_name

        session["user_role"] = user.role

        flash(
            "Login Successful.",
            "success"
        )

        return redirect(
            url_for("admin.dashboard")
        )

    flash(
        "Invalid Email or Password.",
        "danger"
    )

    # Redirect according to role
    if user.role == "admin":

        return redirect(
            url_for("dashboard.dashboard")
        )

    return redirect(
        url_for("customer.home")
    )

# =========================================================
# Customer Registration
# =========================================================

@auth.route("/register", methods=["GET", "POST"])
def register():
    """
    Register a new customer.
    """

    if request.method == "POST":

        full_name = request.form.get("full_name").strip()

        email = request.form.get("email").strip().lower()

        password = request.form.get("password")

        # Check existing email
        existing_user = User.query.filter_by(
            email=email
        ).first()

        if existing_user:

            flash(
                "Email already registered.",
                "danger"
            )

            return redirect(
                url_for("auth.register")
            )

        # Create customer account
        customer = User(

            full_name=full_name,

            email=email,

            password=generate_password_hash(password),

            role="customer"

        )

        db.session.add(customer)

        db.session.commit()

        flash(
            "Registration successful. Please login.",
            "success"
        )

        return redirect(
            url_for("auth.login")
        )

    return render_template(
        "auth/register.html"
    )
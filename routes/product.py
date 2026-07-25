"""
=========================================================
BlinkMart

Product Routes

Purpose:
This file manages all product related
operations.
=========================================================
"""

# Import Required Modules
from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    session,
    flash
)

# Import Database and Models
from models.user import db
from models.product import Product
from models.category import Category
import os

from werkzeug.utils import secure_filename

# Create Product Blueprint
product = Blueprint(
    "product",
    __name__
)

# =========================================================
# Product List
# =========================================================

@product.route("/products")
def products():
    """
    Display all products.
    """

    if "user_id" not in session:

        flash(
            "Please login first.",
            "warning"
        )

        return redirect(
            url_for("auth.login")
        )

    # Read search keyword
    search = request.args.get(
        "search",
        ""
    ).strip()

    # Search
    if search:

        product_list = Product.query.filter(

            Product.name.ilike(
                f"%{search}%"
            )

        ).order_by(

            Product.id.desc()

        ).all()

    else:

        product_list = Product.query.order_by(

            Product.id.desc()

        ).all()

    return render_template(

        "product/products.html",

        products=product_list,

        search=search

    )

description = db.Column(
    db.Text,
    nullable=True
)

# =========================================================
# Add Product
# =========================================================

@product.route("/add-product", methods=["GET", "POST"])
def add_product():
    """
    Display and save a new product.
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

    # Get all categories
    categories = Category.query.order_by(
        Category.name.asc()
    ).all()

    # Save product
    
    if request.method == "POST":

        # Read form data
        name = request.form.get("name").strip()

        price = float(
            request.form.get("price")
        )

        stock = int(
            request.form.get("stock")
        )

        category_id = int(
            request.form.get("category")
        )

        # Read uploaded image
        image = request.files.get("image")

        # Default image name
        image_name = None

        # Save uploaded image
        if image and image.filename != "":

            image_name = secure_filename(
                image.filename
            )

            image.save(
                os.path.join(
                    "static/uploads",
                    image_name
                )
            )

        # Create Product
        new_product = Product(

            name=name,

            price=price,

            stock=stock,

            category_id=category_id,

            image=image_name

        )

        # Save product
        db.session.add(new_product)

        db.session.commit()

        flash(
            "Product added successfully.",
            "success"
        )

        return redirect(
            url_for("product.products")
        )
    
    return render_template(
    "product/add_product.html",
    categories=categories
)
    

# =========================================================
# Edit Product
# =========================================================

@product.route("/edit-product/<int:id>", methods=["GET", "POST"])
def edit_product(id):
    """
    Display and update product information.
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

    # Find product
    product_data = Product.query.get_or_404(id)

    # Load categories
    categories = Category.query.order_by(
        Category.name.asc()
    ).all()

    # Update product
    if request.method == "POST":

        product_data.name = request.form.get("name").strip()

        product_data.price = float(
            request.form.get("price")
        )

        product_data.stock = int(
            request.form.get("stock")
        )

        product_data.category_id = int(
            request.form.get("category")
        )

        db.session.commit()

        flash(
            "Product updated successfully.",
            "success"
        )

        return redirect(
            url_for("product.products")
        )

    return render_template(
        "product/edit_product.html",
        product=product_data,
        categories=categories
    )

# =========================================================
# Delete Product
# =========================================================

@product.route("/delete-product/<int:id>")
def delete_product(id):
    """
    Delete a product.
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

    # Find product
    product_data = Product.query.get_or_404(id)

    # Delete product
    db.session.delete(product_data)

    db.session.commit()

    flash(
        "Product deleted successfully.",
        "success"
    )

    return redirect(
        url_for("product.products")
    )

# =========================================================
# Product Details
# =========================================================

@product.route("/product/<int:id>")
def product_details(id):
    """
    Display product details.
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

    # Find product
    product_data = Product.query.get_or_404(id)

    return render_template(

        "product/product_details.html",

        product=product_data

    )
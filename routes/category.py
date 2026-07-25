"""
=========================================================
BlinkMart

Category Routes

Purpose:
This file manages all category related
operations such as listing and adding categories.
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

# Import Database and Category Model
from models.user import db
from models.category import Category

# Create Category Blueprint
category = Blueprint(
    "category",
    __name__
)


# =========================================================
# Category List
# =========================================================

@category.route("/categories")
def categories():
    """
    Display all categories.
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

    # Retrieve all categories
    category_list = Category.query.order_by(
        Category.id.desc()
    ).all()

    return render_template(
        "category/categories.html",
        categories=category_list
    )

# =========================================================
# Add Category
# =========================================================

@category.route("/add-category", methods=["GET", "POST"])
def add_category():
    """
    Display and save a new category.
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

    # Save category
    if request.method == "POST":

        # Read form data
        name = request.form.get("name").strip()

        description = request.form.get(
            "description"
        ).strip()

        # Check duplicate category
        existing = Category.query.filter_by(
            name=name
        ).first()

        if existing:

            flash(
                "Category already exists.",
                "danger"
            )

            return redirect(
                url_for("category.add_category")
            )

        # Create category
        new_category = Category(

            name=name,

            description=description

        )

        db.session.add(new_category)

        db.session.commit()

        flash(
            "Category added successfully.",
            "success"
        )

        return redirect(
            url_for("category.categories")
        )

    return render_template(
        "category/add_category.html"
    )

# =========================================================
# Edit Category
# =========================================================

@category.route("/edit-category/<int:id>", methods=["GET", "POST"])
def edit_category(id):
    """
    Update an existing category.
    """

    # Check login
    if "user_id" not in session:

        flash("Please login first.", "warning")

        return redirect(url_for("auth.login"))

    # Find category
    category_data = Category.query.get_or_404(id)

    # Update category
    if request.method == "POST":

        # Read form data
        name = request.form.get("name").strip()
        description = request.form.get("description").strip()

        # Check duplicate category name
        existing = Category.query.filter(
            Category.name == name,
            Category.id != id
        ).first()

        if existing:

            flash(
                "Category name already exists.",
                "danger"
            )

            return redirect(
                url_for(
                    "category.edit_category",
                    id=id
                )
            )

        # Update category
        category_data.name = name
        category_data.description = description

        db.session.commit()

        flash(
            "Category updated successfully.",
            "success"
        )

        return redirect(
            url_for("category.categories")
        )

    return render_template(
        "category/edit_category.html",
        category=category_data
    )

# =========================================================
# Delete Category
# =========================================================

@category.route("/delete-category/<int:id>")
def delete_category(id):
    """
    Delete a category.
    """

    # Check login
    if "user_id" not in session:

        flash("Please login first.", "warning")

        return redirect(url_for("auth.login"))

    category_data = Category.query.get_or_404(id)

    db.session.delete(category_data)

    db.session.commit()

    flash(
        "Category deleted successfully.",
        "success"
    )

    return redirect(
        url_for("category.categories")
    )
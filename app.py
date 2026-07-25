"""
=========================================================
BlinkMart

Main Application File

Purpose:
This file starts the Flask application and
loads the application configuration.
=========================================================
"""

# Import Flask
from flask import Flask

# Import configuration
from config import Config
from routes.auth import auth
from models.user import db
from routes.admin import admin
from models.category import Category
from routes.category import category
from models.product import Product
from routes.product import product
from routes.customer import customer
from models.cart import Cart
from routes.cart import cart
from models.order import Order
from models.order_item import OrderItem
from routes.order import order
from routes.admin_order import admin_order


# Create Flask application
app = Flask(__name__)

# Load configuration
app.config.from_object(Config)

# Initialize Database
db.init_app(app)

# Register Authentication Blueprint
app.register_blueprint(auth)

app.register_blueprint(admin)

app.register_blueprint(category)

app.register_blueprint(product)

app.register_blueprint(customer)

app.register_blueprint(cart)

app.register_blueprint(order)

app.register_blueprint(admin_order)

# Create database tables
with app.app_context():

    db.create_all()



# Run Application
if __name__ == "__main__":

    app.run(debug=True)
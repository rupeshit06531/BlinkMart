"""
=========================================================
BlinkMart

Application Configuration

Purpose:
This file stores all application configuration
settings in one place.
=========================================================
"""

import os


class Config:
    """
    Application configuration.
    """

    # Secret key for sessions
    SECRET_KEY = os.getenv(
        "SECRET_KEY",
        "change-this-secret-key"
    )

    # SQLite Database
    SQLALCHEMY_DATABASE_URI = "sqlite:///blinkmart.db"

    # Disable modification tracking
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Upload folder
    UPLOAD_FOLDER = "static/uploads"
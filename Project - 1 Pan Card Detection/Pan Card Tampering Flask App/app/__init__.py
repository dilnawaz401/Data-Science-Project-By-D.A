from flask import Flask
import os

app = Flask(__name__)

environment = os.environ.get("APP_ENV", "production")
if environment == "production":
    app.config.from_object("config.DevelopmentConfig")
elif environment == "testing":
    app.config.from_object("config.TestingConfig")
else:
    app.config.from_object("config.ProductionConfig")

from app import views

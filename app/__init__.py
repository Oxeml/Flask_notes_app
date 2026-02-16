from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from config import DevelopmentConfig

db = SQLAlchemy()

def create_app(config_class=DevelopmentConfig):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)

    print(f"DEBUG: Database URI is {app.config['SQLALCHEMY_DATABASE_URI']}")

    from app.routes import main #look for a file routes in app folder
    app.register_blueprint(main) #plugs the routes into the main

    return app
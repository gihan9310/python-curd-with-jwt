import os
from flask_sqlalchemy import SQLAlchemy
from flask import Flask
from flask_jwt_extended import JWTManager

db = SQLAlchemy()
jwt = JWTManager()

def create_app():
    app = Flask(__name__)

    # MySQL connection string: mysql://username:password@host/dbname
    app.config['SQLALCHEMY_DATABASE_URI'] = "mysql://root:root@localhost:3306/students"
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['JWT_SECRET_KEY'] = "super-secret-key"  # change to env var in production
    app.config['JWT_TOKEN_LOCATION'] = ["headers"]  # 👈 fix KeyError
    app.config['JWT_HEADER_NAME'] = "Authorization"
    app.config['JWT_HEADER_TYPE'] = "Bearer"
    db.init_app(app)
    jwt.init_app(app)

    return app

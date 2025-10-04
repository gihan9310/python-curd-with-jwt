from flask import Blueprint, request, jsonify
from flask_jwt_extended import   create_access_token

from dtos.user_dto import user_dto
from services.user_service import create_user, authenticate_user
import logging

auth_bp = Blueprint("auth_bp", __name__)

@auth_bp.route("/register", methods=["POST"])
def register():
    dto = user_dto(**request.json)
    user = create_user(dto)
    if not user:
        return jsonify({"message": "Username already exists"}), 400

    return jsonify({"message": "User registered successfully"}), 201


@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.json
    username = data.get("username")
    password = data.get("password")

    user = authenticate_user(username, password)
    if not user:
        return jsonify({"message": "Invalid credentials"}), 4015
    access_token = create_access_token(identity=str(user.id), expires_delta=False)
    return jsonify({"access_token": access_token})

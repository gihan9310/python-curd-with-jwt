from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required

from services import student_service

student_bp = Blueprint("student_bp", __name__)

@student_bp.route("/students", methods=["GET"])
@jwt_required()
def get_students():
    students = student_service.get_all_students()
    return jsonify([s.to_dict() for s in students])

@student_bp.route("/students/<int:id>", methods=["GET"])
@jwt_required()
def get_student(id):
    student = student_service.get_student_by_id(id)
    if not student:
        return jsonify({"message": "Student not found"}), 404
    return jsonify(student.to_dict())

@student_bp.route("/students", methods=["POST"])
@jwt_required()
def create_student():
    data = request.json
    student = student_service.create_student(data)
    return jsonify(student.to_dict()), 201

@student_bp.route("/students/<int:id>", methods=["PUT"])
@jwt_required()
def update_student(id):
    data = request.json
    student = student_service.update_student(id, data)
    if not student:
        return jsonify({"message": "Student not found"}), 404
    return jsonify(student.to_dict())

@student_bp.route("/students/<int:id>", methods=["DELETE"])
@jwt_required()
def delete_student(id):
    student = student_service.delete_student(id)
    if not student:
        return jsonify({"message": "Student not found"}), 404
    return jsonify({"message": "Student deleted"})

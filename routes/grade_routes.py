from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required

from services.grade_service import get_all_grades
from services.student_service import get_all_students

grade_bp = Blueprint("grade_bp", __name__)

@grade_bp.route("/grades", methods=["GET"])
@jwt_required()
def get_students():
    grades = get_all_grades()
    return jsonify([s.to_dict() for s in grades])
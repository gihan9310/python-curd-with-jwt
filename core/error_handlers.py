# error_handlers.py
from flask import Blueprint, jsonify

errors = Blueprint('errors', __name__)

@errors.app_errorhandler(404)
def not_found_error(e):
    return jsonify({
        "error": "Not Found",
        "message": str(e)
    }), 404


@errors.app_errorhandler(400)
def bad_request_error(e):
    return jsonify({
        "error": "Bad Request",
        "message": str(e)
    }), 404

@errors.app_errorhandler(500)
def internal_error(e):
    return jsonify({
        "error": "Internal Server Error",
        "message": "Something went wrong on the server."
    }), 500

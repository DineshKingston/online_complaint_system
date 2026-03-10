from functools import wraps
from flask import request, jsonify
from flask_jwt_extended import verify_jwt_in_request
from flask_jwt_extended import get_jwt

def jwt_required_custom(fn):

    @wraps(fn)
    def wrapper(*args, **kwargs):

        try:
            verify_jwt_in_request()
        except Exception:
            return jsonify({"message": "Token missing or invalid"}), 401

        return fn(*args, **kwargs)

    return wrapper


def admin_required(fn):

    @wraps(fn)
    def wrapper(*args, **kwargs):

        verify_jwt_in_request()

        claims = get_jwt()

        if claims["role"] != "admin":
            return jsonify({"message": "Admin access required"}), 403

        return fn(*args, **kwargs)

    return wrapper
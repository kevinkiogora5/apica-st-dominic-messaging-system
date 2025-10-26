from flask import Blueprint, request, jsonify
from app.services.Auth_Service import Auth_Service
import traceback

auth_bp = Blueprint("auth", __name__)

# ---------------- Register ----------------
@auth_bp.route("/register", methods=["POST"])
def register():
    try:
        user = Auth_Service.register(request.json)
        return jsonify(user.serialize()), 201
    except ValueError as e:
        return jsonify({"error": str(e)}), 400
    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": "Server error"}), 500


# ---------------- Login ----------------
@auth_bp.route("/login", methods=["POST"])
def login():
    try:
        result = Auth_Service.login(request.json)
        return jsonify(result), 200
    except ValueError as e:
        return jsonify({"error": str(e)}), 400
    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": "Server error"}), 500

from flask import Blueprint, request, jsonify
from app.services.Ministry import Ministry_Service
import traceback

ministry_bp = Blueprint("ministries", __name__)

# ---------------- GET all ministries ----------------
@ministry_bp.route("", methods=["GET"])
def get_ministries():
    try:
        ministries = Ministry_Service.get_ministries()
        return jsonify([m.serialize() for m in ministries]), 200
    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500

# ---------------- CREATE a ministry ----------------
@ministry_bp.route("", methods=["POST"])
def create_ministry():
    try:
        data = request.json
        ministry = Ministry_Service.create_ministry(data)
        return jsonify(ministry.serialize()), 201
    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500

# ---------------- UPDATE a ministry ----------------
@ministry_bp.route("/<int:id>", methods=["PUT"])
def update_ministry(id):
    try:
        data = request.json
        ministry = Ministry_Service.update_ministry(id, data)
        return jsonify(ministry.serialize()), 200
    except ValueError as e:
        return jsonify({"error": str(e)}), 404
    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500

# ---------------- DELETE a ministry ----------------
@ministry_bp.route("/<int:id>", methods=["DELETE"])
def delete_ministry(id):
    try:
        Ministry_Service.delete_ministry(id)
        return jsonify({"message": "Ministry deleted"}), 200
    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500

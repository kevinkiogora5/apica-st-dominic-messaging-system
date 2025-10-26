from flask import Blueprint, request, jsonify
from app.services.Leader import Leader_Service
import traceback

leader_bp = Blueprint("leaders", __name__)

# ---------------- GET all leaders ----------------
@leader_bp.route("", methods=["GET"])
def get_leaders():
    try:
        leaders = Leader_Service.get_leaders()
        return jsonify([l.serialize() for l in leaders]), 200
    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500

# ---------------- CREATE a leader ----------------
@leader_bp.route("", methods=["POST"])
def create_leader():
    try:
        data = request.json
        leader = Leader_Service.create_leader(data)
        return jsonify(leader.serialize()), 201
    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500

# ---------------- UPDATE a leader ----------------
@leader_bp.route("/<int:id>", methods=["PUT"])
def update_leader(id):
    try:
        data = request.json
        leader = Leader_Service.update_leader(id, data)
        return jsonify(leader.serialize()), 200
    except ValueError as e:
        return jsonify({"error": str(e)}), 404
    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500

# ---------------- DELETE a leader ----------------
@leader_bp.route("/<int:id>", methods=["DELETE"])
def delete_leader(id):
    try:
        Leader_Service.delete_leader(id)
        return jsonify({"message": "Leader deleted"}), 200
    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500

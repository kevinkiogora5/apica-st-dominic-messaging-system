from flask import Blueprint, request, jsonify
from app.services.Guest import Guest_Service
import traceback

guest_bp = Blueprint("guests", __name__)

# ---------------- GET all guests ----------------
@guest_bp.route("", methods=["GET"])
def get_guests():
    try:
        guests = Guest_Service.get_guests()
        return jsonify([g.serialize() for g in guests]), 200
    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500

# ---------------- CREATE a guest ----------------
@guest_bp.route("", methods=["POST"])
def create_guest():
    try:
        data = request.json
        guest = Guest_Service.create_guest(data)
        return jsonify(guest.serialize()), 201
    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500

# ---------------- UPDATE a guest ----------------
@guest_bp.route("/<int:id>", methods=["PUT"])
def update_guest(id):
    try:
        data = request.json
        guest = Guest_Service.update_guest(id, data)
        return jsonify(guest.serialize()), 200
    except ValueError as e:
        return jsonify({"error": str(e)}), 404
    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500

# ---------------- DELETE a guest ----------------
@guest_bp.route("/<int:id>", methods=["DELETE"])
def delete_guest(id):
    try:
        Guest_Service.delete_guest(id)
        return jsonify({"message": "Guest deleted"}), 200
    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500

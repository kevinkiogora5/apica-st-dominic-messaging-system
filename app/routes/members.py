from flask import Blueprint, request, jsonify
from app.services.Member import Member_Service
import traceback

member_bp = Blueprint("members", __name__)

# ---------------- GET all members ----------------
@member_bp.route("", methods=["GET"])
def get_members():
    try:
        members = Member_Service.get_members()
        return jsonify([m.serialize() for m in members]), 200
    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500

# ---------------- CREATE a member ----------------
@member_bp.route("", methods=["POST"])
def create_member():
    try:
        data = request.json
        member = Member_Service.create_member(data)
        return jsonify(member.serialize()), 201
    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500

# ---------------- UPDATE a member ----------------
@member_bp.route("/<int:id>", methods=["PUT"])
def update_member(id):
    try:
        data = request.json
        member = Member_Service.update_member(id, data)
        return jsonify(member.serialize()), 200
    except ValueError as e:
        return jsonify({"error": str(e)}), 404
    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500

# ---------------- DELETE a member ----------------
@member_bp.route("/<int:id>", methods=["DELETE"])
def delete_member(id):
    try:
        Member_Service.delete_member(id)
        return jsonify({"message": "Member deleted"}), 200
    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500

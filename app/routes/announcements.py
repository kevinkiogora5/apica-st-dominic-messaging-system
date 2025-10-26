from flask import Blueprint, request, jsonify
from app.services.Announcement import Announcement_Service
import traceback

announcement_bp = Blueprint("announcements", __name__)

# ---------------- LIST all announcements ----------------
@announcement_bp.route("", methods=["GET"])
def get_announcements():
    try:
        announcements = Announcement_Service.get_announcements()
        return jsonify([a.serialize() for a in announcements]), 200
    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500


# ---------------- CREATE announcement ----------------
@announcement_bp.route("", methods=["POST"])
def create_announcement():
    try:
        data = request.json
        title = data.get("title")
        content = data.get("content")

        if not title or not content:
            return jsonify({"error": "Title and content are required"}), 400

        announcement = Announcement_Service.create_announcement(title, content)
        return jsonify(announcement.serialize()), 201
    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500

from flask import Blueprint, request, jsonify
from app.services.Message import Message_Service
from app.services.Report import Report_Service
import traceback

message_bp = Blueprint("messages", __name__)

# ---------------- LIST all messages ----------------
@message_bp.route("", methods=["GET"])
def get_messages():
    try:
        messages = Message_Service.get_messages()
        return jsonify([m.serialize() for m in messages]), 200
    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500


# ---------------- SEND a message ----------------
@message_bp.route("", methods=["POST"])
def send_message():
    try:
        data = request.json
        recipient_group = data.get("recipient_group")  # ministry, members, leaders, guests
        content = data.get("content")
        category = data.get("category", "General Broadcast")  # 🔹 Optional frontend field

        if not content:
            return jsonify({"error": "Message content is required"}), 400

        # 🔹 Call Message service to send
        message, recipients_count = Message_Service.send_message(recipient_group, content)

        # 🔹 Auto-create report after sending
        Report_Service.create_report(
            category=category,
            recipients=recipients_count,
            status="Sent"
        )

        return jsonify(message.serialize()), 201
    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500

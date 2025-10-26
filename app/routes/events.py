# app/routes/event_routes.py
from flask import Blueprint, request, jsonify
from datetime import datetime
from app.services.Event import Event_Service
import traceback

event_bp = Blueprint("events", __name__)

# ---------------- LIST all events ----------------
@event_bp.route("", methods=["GET"])
def get_events():
    try:
        events = Event_Service.get_events()
        return jsonify([e.serialize() for e in events]), 200
    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500


# ---------------- CREATE an event ----------------
@event_bp.route("", methods=["POST"])
def create_event():
    try:
        data = request.json
        title = data.get("title")
        date_str = data.get("date")
        description = data.get("description")
        location = data.get("location")

        if not title or not date_str:
            return jsonify({"error": "Title and date are required"}), 400

        try:
            event_date = datetime.fromisoformat(date_str)
        except ValueError:
            return jsonify({"error": "Invalid date format. Use ISO format (YYYY-MM-DDTHH:MM)"}), 400

        # ✅ Fix: Use keyword arguments to avoid swapped values
        event = Event_Service.create_event(
            title=title,
            date=event_date,
            location=location,
            description=description
        )
        return jsonify(event.serialize()), 201

    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500


# ---------------- UPDATE an event ----------------
@event_bp.route("/<int:event_id>", methods=["PUT"])
def update_event(event_id):
    try:
        data = request.json
        title = data.get("title")
        date_str = data.get("date")
        description = data.get("description")
        location = data.get("location")

        event_date = None
        if date_str:
            try:
                event_date = datetime.fromisoformat(date_str)
            except ValueError:
                return jsonify({"error": "Invalid date format. Use ISO format (YYYY-MM-DDTHH:MM)"}), 400

        # ✅ Fix: Use keyword arguments here too
        event = Event_Service.update_event(
            event_id=event_id,
            title=title,
            date=event_date,
            location=location,
            description=description
        )
        if not event:
            return jsonify({"error": "Event not found"}), 404

        return jsonify(event.serialize()), 200

    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500


# ---------------- DELETE an event ----------------
@event_bp.route("/<int:event_id>", methods=["DELETE"])
def delete_event(event_id):
    try:
        event = Event_Service.delete_event(event_id)
        if not event:
            return jsonify({"error": "Event not found"}), 404

        return jsonify({"message": "Event deleted successfully"}), 200

    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500

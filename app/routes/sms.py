from flask import Blueprint, jsonify, request
from datetime import datetime
import traceback

sms_bp = Blueprint("sms", __name__)

# 🔹 In-memory storage (replace with DB in production)
SMS_BALANCE = {"balance": 500}  # starting balance (500 SMS)
SMS_PACKAGES = [
    {"id": "1", "name": "Starter Pack", "sms": 500, "price": 250},
    {"id": "2", "name": "Standard Pack", "sms": 1000, "price": 450},
    {"id": "3", "name": "Business Pack", "sms": 5000, "price": 2000},
]

# ---------------- GET Balance ----------------
@sms_bp.route("/balance", methods=["GET"])
def get_balance():
    try:
        return jsonify({"balance": SMS_BALANCE["balance"]}), 200
    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500


# ---------------- GET Packages ----------------
@sms_bp.route("/packages", methods=["GET"])
def get_packages():
    try:
        return jsonify(SMS_PACKAGES), 200
    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500


# ---------------- Top-up with MPESA (Simulation) ----------------
@sms_bp.route("/topup", methods=["POST"])
def topup():
    try:
        data = request.json
        package_id = data.get("packageId")
        phone = data.get("phone")

        if not phone:
            return jsonify({"success": False, "message": "Phone number required"}), 400

        package = next((p for p in SMS_PACKAGES if p["id"] == package_id), None)
        if not package:
            return jsonify({"success": False, "message": "Invalid package"}), 400

        # 🔹 Here you’d call MPESA Daraja API. For now, we simulate success.
        SMS_BALANCE["balance"] += package["sms"]

        return jsonify({
            "success": True,
            "message": f"Top-up successful for {package['sms']} SMS",
            "newBalance": SMS_BALANCE["balance"],
            "timestamp": datetime.utcnow().isoformat()
        }), 200

    except Exception as e:
        traceback.print_exc()
        return jsonify({"success": False, "message": str(e)}), 500

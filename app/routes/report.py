from flask import Blueprint, request, jsonify
from app.services.Report import Report_Service
import traceback
from datetime import datetime

report_bp = Blueprint("reports", __name__)

# ---------------- GET all reports ----------------
@report_bp.route("", methods=["GET"])
def get_reports():
    try:
        reports = Report_Service.get_reports()
        return jsonify([r.serialize() for r in reports]), 200
    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500


# ---------------- CREATE a report ----------------
@report_bp.route("", methods=["POST"])
def create_report():
    try:
        data = request.json
        category = data.get("category")
        recipients = data.get("recipients", 0)
        status = data.get("status", "Pending")
        date = data.get("date")

        if not category:
            return jsonify({"error": "Category is required"}), 400

        report = Report_Service.create_report(
            category,
            recipients,
            status,
            datetime.fromisoformat(date) if date else None
        )
        return jsonify(report.serialize()), 201
    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500


# ---------------- UPDATE a report ----------------
@report_bp.route("/<int:report_id>", methods=["PUT"])
def update_report(report_id):
    try:
        data = request.json
        report = Report_Service.update_report(report_id, data)
        if not report:
            return jsonify({"error": "Report not found"}), 404
        return jsonify(report.serialize()), 200
    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500


# ---------------- DELETE a report ----------------
@report_bp.route("/<int:report_id>", methods=["DELETE"])
def delete_report(report_id):
    try:
        report = Report_Service.delete_report(report_id)
        if not report:
            return jsonify({"error": "Report not found"}), 404
        return jsonify({"message": "Report deleted"}), 200
    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500

from flask import Blueprint, request, jsonify
from app.services.MessageTemplate import MessageTemplate_Service
import traceback

template_bp = Blueprint("templates", __name__)

# ---------------- LIST all templates ----------------
@template_bp.route("", methods=["GET"])
def get_templates():
    try:
        templates = MessageTemplate_Service.get_templates()
        return jsonify([t.serialize() for t in templates]), 200
    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500


# ---------------- CREATE a template ----------------
@template_bp.route("", methods=["POST"])
def create_template():
    try:
        data = request.json
        title = data.get("title")
        content = data.get("content")

        if not title or not content:
            return jsonify({"error": "Title and content are required"}), 400

        template = MessageTemplate_Service.create_template(title, content)
        return jsonify(template.serialize()), 201
    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500


# ---------------- DELETE a template ----------------
@template_bp.route("/<int:template_id>", methods=["DELETE"])
def delete_template(template_id):
    try:
        template = MessageTemplate_Service.delete_template(template_id)
        if not template:
            return jsonify({"error": "Template not found"}), 404
        return jsonify({"message": "Template deleted"}), 200
    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500


# ---------------- UPDATE a template ----------------
@template_bp.route("/<int:template_id>", methods=["PUT"])
def update_template(template_id):
    try:
        data = request.json
        template = MessageTemplate_Service.update_template(
            template_id,
            title=data.get("title"),
            content=data.get("content"),
        )
        if not template:
            return jsonify({"error": "Template not found"}), 404
        return jsonify(template.serialize()), 200
    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500

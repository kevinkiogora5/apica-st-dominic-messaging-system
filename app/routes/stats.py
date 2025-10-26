from flask import Blueprint, jsonify
from app.models.Message import Message, db
from app.models.Report import Report
from datetime import datetime, timedelta

stats_bp = Blueprint("stats", __name__)

@stats_bp.route("/delivery", methods=["GET"])
def get_delivery_stats():
    try:
        # 📅 Define time range: last 7 days
        today = datetime.utcnow().date()
        week_ago = today - timedelta(days=6)

        # ✅ Delivered & Pending counts (from Report table)
        delivered_count = Report.query.filter(
            Report.status == "Delivered",
            Report.date >= week_ago
        ).count()

        pending_count = Report.query.filter(
            Report.status == "Pending",
            Report.date >= week_ago
        ).count()

        # 📊 Success rate
        total = delivered_count + pending_count
        success_rate = round((delivered_count / total) * 100, 2) if total > 0 else 0

        # 📅 Daily breakdown (last 7 days)
        daily_stats = []
        for i in range(7):
            day = week_ago + timedelta(days=i)
            delivered = Report.query.filter(
                Report.status == "Delivered",
                db.func.date(Report.date) == day
            ).count()
            pending = Report.query.filter(
                Report.status == "Pending",
                db.func.date(Report.date) == day
            ).count()

            daily_stats.append({
                "name": day.strftime("%a"),  # Mon, Tue, ...
                "delivered": delivered,
                "pending": pending
            })

        return jsonify({
            "delivered": delivered_count,
            "pending": pending_count,
            "successRate": success_rate,
            "daily": daily_stats
        }), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500

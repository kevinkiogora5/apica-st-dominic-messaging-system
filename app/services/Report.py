from app.models.Report import Report, db
from datetime import datetime

class Report_Service:

    # ---------------- GET all reports ----------------
    @staticmethod
    def get_reports():
        return Report.query.order_by(Report.date.desc()).all()

    # ---------------- CREATE a report ----------------
    @staticmethod
    def create_report(category, recipients=0, status="Pending", date=None):
        report = Report(
            category=category,
            recipients=recipients,
            status=status,
            date=date or datetime.utcnow()
        )
        db.session.add(report)
        db.session.commit()
        return report

    # ---------------- UPDATE a report ----------------
    @staticmethod
    def update_report(report_id, data):
        report = Report.query.get(report_id)
        if not report:
            return None

        if "category" in data:
            report.category = data["category"]
        if "recipients" in data:
            report.recipients = data["recipients"]
        if "status" in data:
            report.status = data["status"]
        if "date" in data:
            report.date = datetime.fromisoformat(data["date"])

        db.session.commit()
        return report

    # ---------------- DELETE a report ----------------
    @staticmethod
    def delete_report(report_id):
        report = Report.query.get(report_id)
        if not report:
            return None

        db.session.delete(report)
        db.session.commit()
        return report

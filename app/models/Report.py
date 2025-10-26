from app.models.Extension import db
from datetime import datetime

class Report(db.Model):
    __tablename__ = "reports"

    id = db.Column(db.Integer, primary_key=True)
    category = db.Column(db.String(100), nullable=False)
    recipients = db.Column(db.Integer, default=0)
    status = db.Column(db.String(50), default="Pending")
    date = db.Column(db.DateTime, default=datetime.utcnow)

    def serialize(self):
        return {
            "id": self.id,
            "category": self.category,
            "recipients": self.recipients,
            "status": self.status,
            "date": self.date.isoformat() if self.date else None
        }

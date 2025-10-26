from datetime import datetime
from app.models.Extension import db

class Announcement(db.Model):
    __tablename__ = "announcements"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150), nullable=False)
    content = db.Column(db.Text, nullable=False)
    recipient_type = db.Column(db.String(50), nullable=False)  
    # options: "member", "leader", "ministry", "guest"
    recipient_id = db.Column(db.Integer, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def serialize(self):
        return {
            "id": self.id,
            "title": self.title,
            "content": self.content,
            "recipient_type": self.recipient_type,
            "recipient_id": self.recipient_id,
            "created_at": self.created_at.isoformat() if self.created_at else None,
        }

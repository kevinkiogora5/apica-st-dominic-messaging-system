from datetime import datetime
from app.models.Extension import db

class Leader(db.Model):
    __tablename__ = "leaders"

    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(120), nullable=False)
    phone = db.Column(db.String(20), nullable=False, unique=True)
    role = db.Column(db.String(100), nullable=True)
    ministry_id = db.Column(db.Integer, db.ForeignKey("ministries.id"), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    ministry = db.relationship("Ministry", back_populates="leaders")

    def serialize(self):
        return {
            "id": self.id,
            "full_name": self.full_name,
            "phone": self.phone,
            "role": self.role,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "ministry": {
                "id": self.ministry.id,
                "name": self.ministry.name
            } if self.ministry else None
        }

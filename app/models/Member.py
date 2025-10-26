from datetime import datetime
from app.models.Extension import db

class Member(db.Model):
    __tablename__ = "members"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)   # ✅ matches frontend
    phone = db.Column(db.String(20), nullable=False, unique=True)
    email = db.Column(db.String(120), unique=True, nullable=True)
    status = db.Column(db.String(20), default="active", nullable=False)  # ✅ new field
    ministry_id = db.Column(db.Integer, db.ForeignKey("ministries.id"), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    ministry = db.relationship("Ministry", backref="members")

    def serialize(self):
        return {
            "id": self.id,
            "name": self.name,
            "phone": self.phone,
            "email": self.email,
            "status": self.status,  # ✅ included in JSON
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "ministry": {
                "id": self.ministry.id,
                "name": self.ministry.name
            } if self.ministry else None
        }

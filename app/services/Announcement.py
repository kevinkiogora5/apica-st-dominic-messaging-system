from app.models.Announcement import Announcement, db
import datetime

class Announcement_Service:

    # ---------------- GET Announcements ----------------
    @staticmethod
    def get_announcements():
        return Announcement.query.order_by(Announcement.created_at.desc()).all()

    # ---------------- CREATE Announcement ----------------
    @staticmethod
    def create_announcement(title, content):
        announcement = Announcement(
            title=title,
            content=content,
            created_at=datetime.datetime.utcnow()
        )
        db.session.add(announcement)
        db.session.commit()
        return announcement

from app.models.Guest import Guest, db
from datetime import datetime

class Guest_Service:

    @staticmethod
    def get_guests():
        return Guest.query.all()

    @staticmethod
    def create_guest(data):
        guest = Guest(
            name=data.get("name"),
            phone=data.get("phone"),
            email=data.get("email"),
            visit_date=datetime.fromisoformat(data.get("visit_date")).date() if data.get("visit_date") else None,
            notes=data.get("notes"),
            event_id=data.get("event_id")  # ✅ handle event_id
        )
        db.session.add(guest)
        db.session.commit()
        return guest

    @staticmethod
    def update_guest(id, data):
        guest = Guest.query.get(id)
        if not guest:
            raise ValueError("Guest not found")

        guest.name = data.get("name", guest.name)
        guest.phone = data.get("phone", guest.phone)
        guest.email = data.get("email", guest.email)
        if data.get("visit_date"):
            guest.visit_date = datetime.fromisoformat(data.get("visit_date")).date()
        guest.notes = data.get("notes", guest.notes)
        guest.event_id = data.get("event_id", guest.event_id)  # ✅ update event link

        db.session.commit()
        return guest

    @staticmethod
    def delete_guest(id):
        guest = Guest.query.get(id)
        if not guest:
            raise ValueError("Guest not found")

        db.session.delete(guest)
        db.session.commit()

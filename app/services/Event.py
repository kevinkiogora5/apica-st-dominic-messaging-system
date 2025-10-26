from app.models.Event import Event, db
import datetime

class Event_Service:

    # ---------------- GET Events ----------------
    @staticmethod
    def get_events():
        return Event.query.order_by(Event.date.asc()).all()

    # ---------------- GET Event by ID ----------------
    @staticmethod
    def get_event(event_id):
        return Event.query.get(event_id)

    # ---------------- CREATE Event ----------------
    @staticmethod
    def create_event(title, date, location, description=None):
        event = Event(
            title=title,
            date=date,
            description=description,
            location=location,
            created_at=datetime.datetime.utcnow()
        )
        db.session.add(event)
        db.session.commit()
        return event

    # ---------------- UPDATE Event ----------------
    @staticmethod
    def update_event(event_id, title=None, date=None, location=None, description=None):
        event = Event.query.get(event_id)
        if not event:
            return None

        if title is not None:
            event.title = title
        if date is not None:
            event.date = date
        if location is not None:
            event.location = location
        if description is not None:
            event.description = description

        db.session.commit()
        return event

    # ---------------- DELETE Event ----------------
    @staticmethod
    def delete_event(event_id):
        event = Event.query.get(event_id)
        if not event:
            return None

        db.session.delete(event)
        db.session.commit()
        return event

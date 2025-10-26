from app.models.Message import Message, db
from app.models.Member import Member
from app.models.Leader import Leader
from app.models.Guest import Guest
from app.models.Ministry import Ministry
from app.models.User import User
from app.services.sms_service import SMSService
from datetime import datetime

sms_service = SMSService()

class Message_Service:

    @staticmethod
    def send_message(sender_id, content, member_ids=None, leader_ids=None, guest_ids=None,
                     ministry_ids=None, send_to_all_members=False, send_to_all_leaders=False):
        if not content:
            raise ValueError("Message content is required")

        sender = User.query.get(sender_id)
        if not sender:
            raise ValueError("Sender not found")

        # Save message in DB
        message = Message(content=content, sender_id=sender_id, created_at=datetime.utcnow())
        db.session.add(message)
        db.session.commit()

        phone_numbers = []

        # ✅ Members
        if member_ids:
            members = Member.query.filter(Member.id.in_(member_ids)).all()
            phone_numbers.extend([m.phone for m in members if m.phone])

        if ministry_ids:
            ministries = Ministry.query.filter(Ministry.id.in_(ministry_ids)).all()
            for ministry in ministries:
                phone_numbers.extend([m.phone for m in ministry.members if m.phone])

        if send_to_all_members:
            all_members = Member.query.all()
            phone_numbers.extend([m.phone for m in all_members if m.phone])

        # ✅ Leaders
        if leader_ids:
            leaders = Leader.query.filter(Leader.id.in_(leader_ids)).all()
            phone_numbers.extend([l.phone for l in leaders if l.phone])

        if send_to_all_leaders:
            all_leaders = Leader.query.all()
            phone_numbers.extend([l.phone for l in all_leaders if l.phone])

        # ✅ Guests
        if guest_ids:
            guests = Guest.query.filter(Guest.id.in_(guest_ids)).all()
            phone_numbers.extend([g.phone for g in guests if g.phone])

        # Deduplicate numbers
        phone_numbers = list(set(phone_numbers))

        if not phone_numbers:
            raise ValueError("No valid recipients found")

        # ✅ Send SMS via HostPinnacle
        sms_service.send_sms(phone_numbers, content)

        recipients_count = len(phone_numbers)

        # Return message + recipients count (needed for Reports)
        return message, recipients_count

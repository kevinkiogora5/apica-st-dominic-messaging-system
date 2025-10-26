from app.models.Member import Member, db

class Member_Service:

    @staticmethod
    def get_members():
        return Member.query.all()

    @staticmethod
    def create_member(data):
        member = Member(
            name=data.get("name"),
            phone=data.get("phone"),
            email=data.get("email"),
            status=data.get("status", "active"),   # ✅ handle status (default active)
            ministry_id=data.get("ministry_id")
        )
        db.session.add(member)
        db.session.commit()
        return member

    @staticmethod
    def update_member(id, data):
        member = Member.query.get(id)
        if not member:
            raise ValueError("Member not found")

        member.name = data.get("name", member.name)
        member.phone = data.get("phone", member.phone)
        member.email = data.get("email", member.email)
        member.status = data.get("status", member.status)   # ✅ allow updating status
        member.ministry_id = data.get("ministry_id", member.ministry_id)

        db.session.commit()
        return member

    @staticmethod
    def delete_member(id):
        member = Member.query.get(id)
        if not member:
            raise ValueError("Member not found")

        db.session.delete(member)
        db.session.commit()

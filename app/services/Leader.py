from app.models.Leader import Leader, db

class Leader_Service:

    @staticmethod
    def get_leaders():
        return Leader.query.all()

    @staticmethod
    def create_leader(data):
        leader = Leader(
            full_name=data.get("full_name"),
            phone=data.get("phone"),
            role=data.get("role"),
            ministry_id=data.get("ministry_id")
        )
        db.session.add(leader)
        db.session.commit()
        return leader

    @staticmethod
    def update_leader(id, data):
        leader = Leader.query.get(id)
        if not leader:
            raise ValueError("Leader not found")

        leader.full_name = data.get("full_name", leader.full_name)
        leader.phone = data.get("phone", leader.phone)
        leader.role = data.get("email", leader.role)
        leader.ministry_id = data.get("ministry_id", leader.ministry_id)

        db.session.commit()
        return leader

    @staticmethod
    def delete_leader(id):
        leader = Leader.query.get(id)
        if not leader:
            raise ValueError("Leader not found")

        db.session.delete(leader)
        db.session.commit()

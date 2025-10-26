from app.models.Ministry import Ministry, db

class Ministry_Service:

    @staticmethod
    def get_ministries():
        return Ministry.query.all()

    @staticmethod
    def create_ministry(data):
        ministry = Ministry(name=data.get("name"), description=data.get("description"))
        db.session.add(ministry)
        db.session.commit()
        return ministry

    @staticmethod
    def update_ministry(id, data):
        ministry = Ministry.query.get(id)
        if not ministry:
            raise ValueError("Ministry not found")

        ministry.name = data.get("name", ministry.name)
        ministry.description = data.get("description", ministry.description)

        db.session.commit()
        return ministry

    @staticmethod
    def delete_ministry(id):
        ministry = Ministry.query.get(id)
        if not ministry:
            raise ValueError("Ministry not found")

        db.session.delete(ministry)
        db.session.commit()

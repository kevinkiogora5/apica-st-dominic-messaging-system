from app.models.User import User, db
from app.utils.jwt_helper import create_jwt

class Auth_Service:

    @staticmethod
    def register(data):
        if not data.get("username") or not data.get("email") or not data.get("password"):
            raise ValueError("Missing required fields")

        if User.query.filter_by(username=data["username"]).first():
            raise ValueError("Username already exists")
        if User.query.filter_by(email=data["email"]).first():
            raise ValueError("Email already exists")

        user = User(
            username=data["username"],
            email=data["email"],
            role=data.get("role", "member")
        )
        user.set_password(data["password"])

        db.session.add(user)
        db.session.commit()
        return user

    @staticmethod
    def login(data):
        user = User.query.filter_by(username=data.get("username")).first()
        if not user or not user.check_password(data.get("password")):
            raise ValueError("Invalid username or password")

        token = create_jwt(user.id, user.role)
        return {"user": user.serialize(), "token": token}

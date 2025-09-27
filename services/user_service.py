from models.user import User
from config import db

def create_user(username, password):
    if User.query.filter_by(username=username).first():
        return None  # username already exists
    user = User(username=username)
    user.set_password(password)
    db.session.add(user)
    db.session.commit()
    return user

def authenticate_user(username, password):
    user = User.query.filter_by(username=username).first()
    if user and user.check_password(password):
        return user
    return None

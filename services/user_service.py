from dtos.user_dto import user_dto
from models.user import User
from config import db
from flask import abort


def create_user(dto:user_dto):
    if User.query.filter_by(username=dto.user_name).first():
        abort(400, description="Already used username.") #username already exists
    if User.query.filter_by(email=dto.email).first():
        abort(400, description="Already used email address.") #"" # Email already exists
    user = User(username=dto.user_name, email=dto.email ,dob=dto.dob,  first_name=dto.first_name, last_name=dto.last_name, mobile=dto.mobile,)
    db.session.add(user)
    user.set_password(dto.password)

    db.session.add(user)
    db.session.commit()
    return user

def authenticate_user(username, password):
    user = User.query.filter_by(username=username).first()
    if user and user.check_password(password):
        return user
    return None

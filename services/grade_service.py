from models.grade import Grade
from config import db

def get_all_grades():
    return Grade.query.all()
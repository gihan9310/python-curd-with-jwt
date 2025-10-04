from config import db

class Grade(db.Model):
    __tablename__ = 'grades'
    __allow_unmapped__ = True  # 👈 allows legacy annotations

    id = db.Column(db.Integer, primary_key=True)
    name:db.Column(db.String(100), unique=False, nullable=False)
    grade:db.Column(db.String(100), unique=False, nullable=False)
    sub_grade:db.Column(db.String(100), unique=False, nullable=False)

    def to_dict(self):
        return {"id": self.id, "name": self.name, "grade": self.grade}
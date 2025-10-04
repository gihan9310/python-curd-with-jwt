class grade_dto:
    id:int
    name:str
    grade:int
    sub_grade:str
    def __init__(self, name:str, grade:int, sub_grade:str ,id:int):
        self.name = name
        self.grade = grade
        self.sub_grade = sub_grade
        self.id = id
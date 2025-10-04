from datetime import date

class user_dto:
   id: int
   name: str
   grade: int
   sub_grade: int
   user_name:str
   password :str
   email :str
   dob:date
   first_name:str
   last_name:str
   mobile:str

   def __init__(self, user_name:str, password:str, email:str, dob:date, first_name:str, last_name:str,mobile:str):
    self.user_name = user_name
    self.password = password
    self.email = email
    self.dob = dob
    self.first_name = first_name
    self.last_name = last_name
    self.mobile = mobile
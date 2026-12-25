#Q15.Create a class Teacher with name.Create a class Coursethat is associated with a Teacher.Display course and teacher details.

class teacher:
    def __init__(self,name):
        self.name=name
        

    def print_teacher_details(self):
        print(f"teacher name:{self.name}") 
        

class course():
    def __init__(self,name,teacher):
        self.name=name
        self.teacher=teacher

    def display(self): 
        print(f"course name:{self.name}") 
        self.teacher.print_teacher_details()
a=teacher(5000)
p=course("iot",a)
p.display()

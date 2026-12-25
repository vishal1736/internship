#Q5.Create a class Student with name and marks.Add a method to display student details.
class student:
    def __init__(self,name:str,marks:float):
       self.name=name
       self.marks=marks
    def display_student_details(self):
        print(f"student name:{self.name}")
        print(f"student marks:{self.marks}")

s1=student("raiyan",99.80)
s1.display_student_details()
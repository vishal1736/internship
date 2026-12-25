#Q16.Create a class Student with name.Create a class Classroom that stores a list of students.Add a method to display all student names
class student:
    def __init__(self,name):
        self.name=name
        

    def print_student_details(self):
        print(f"student name:{self.name}") 


class classroom:
    def __init__(self, course, student1,student2):
        self.course=course
        self.student1=student1
        self.student2=student2

    def display(self): 
        print(f"course name:{self.course}") 
        self.student1.print_student_details()    
        self.student2.print_student_details()    
        


      
a=student("vishal")
b=student("sarthak")

p=classroom("iot",a,b)
p.display()
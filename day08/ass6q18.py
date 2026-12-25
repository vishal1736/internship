#Q18.
#Create a class 
#Employee
# with name and salary.
#Create a class 
#Company
 #that stores multiple employees.
#Add a method to display all employee details.
class Employee:
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
        

    def print_Employee_details(self):
        print(f"employee name:{self.name}") 
        print(f"employee salary :{self.salary}") 


class cart:
    def __init__(self,Employee1,Employee2,Employee3,Employee4):
        self.Employee1=Employee1
        self.Employee2=Employee2
        self.Employee3=Employee3
        self.Employee4=Employee4
     


    def display(self): 
        self.Employee1.print_Employee_details()    
        self.Employee2.print_Employee_details()
        self.Employee3.print_Employee_details() 
        self.Employee4.print_Employee_details()    
        


      
a=Employee("shreyash",40000)
b=Employee("manthan",70000)
c=Employee("raiyan",90000)
d=Employee("vishal",90000)
p=cart(a,b,c,d)
p.display()
        
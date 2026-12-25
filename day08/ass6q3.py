#Q3.
#Create a class 
#Rectangle
 #with length and width.
#Add a method to calculate and return the area.
class Rectangle:
    def __init__(self,length:float,width:float):
        self.length=length
        self.width=width

    def calculate_area(self):
        return self.length*self.width

r1=Rectangle(32.12,24.23)
print(f"area of rectangle:",r1.calculate_area())



    
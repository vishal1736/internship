#Q4.Create a class Circlewith radius.Add a method to calculate the area
class circle:
    def __init__(self,radius:float):
       self.radius=radius
    def calculate_area(self):
        return 3.14*self.radius*self.radius

c1=circle(32.12)
print(f"area of circle:",c1.calculate_area())
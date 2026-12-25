#Q14.Create a class Battery with capacity.Create a class Mobile that contains a Batteryobject.Display mobile and battery details.
class battery:
    def __init__(self,capacity):
        self.capacity=capacity
        

    def print_battery_details(self):
        print(f"capacity:{self.capacity}") 
        

class mobile():
    def __init__(self,brand,battery):
        self.brand=brand
        self.battery=battery

    def display(self): 
        print(f"brand name of mobile:{self.brand}") 
        self.battery.print_battery_details()
a=battery(5000)
p=mobile("samsung",a)
p.display()

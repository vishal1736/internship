#Q2.Create a class Car with attributes: brand and model.Add a method to display car details
class car:
    def __init__(self,brand:str,model:str):
        self.brand=brand
        self.model=model

    def display_details(self):
        print(f"car brand name:{self.brand}")
        print(f"car MODEL name:{self.model}")

c1=car("mahindra","scorpio N")
c1.display_details()

#Create a class Engine with attribute power.Create a class Car that has an Engineobject.Display car and engine details.
class engine:
    def __init__(self,power:int):
        self.power=power

    def print_engine_details(self):
        print(f"engine power:{self.power}") 

class car():
    def __init__(self,brand:str,engine):
        self.brand=brand
        self.engine=engine

    def display(self): 
        print(f"car brand:{self.brand}") 
        self.engine.print_engine_details()
e=engine(150 )
c=car("mahindra",e)
c.display()



        
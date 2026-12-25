#Q1.Create a class Personwith attributes: name and age.Create an object and print its details
class person:
    def __init__(self,name:str,age:int):
        self.name=name
        self.age=age
    
    def print_details(self):
        print(f"Name:{self.name}")
        print(f"age:{self.age}")
p1=person("aaa",30)
p1.print_details()


    


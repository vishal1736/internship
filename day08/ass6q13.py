#Q13.Create a class Address with city and state.Create a class Person that has an Address object.Display person and address details.
class address:
    def __init__(self,city,state):
        self.city=city
        self.state=state

    def print_address(self):
        print(f"city:{self.city}") 
        print(f"state:{self.state}") 

class person():
    def __init__(self,name,address):
        self.name=name
        self.address=address

    def display(self): 
        print(f"name of person:{self.name}") 
        self.address.print_address()
a=address("jaysingpur","maharashtra")
p=person("vishal",a)
p.display()

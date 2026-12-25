#Q6.Create a class Calculator with methods:add(a, b)subtract(a, b)multiply(a, b)divide(a, b)
class calculator:
    def __init__(self,a:int,b:int):
       self.a=a
       self.b=b
    def add(self):
       return self.a+self.b
    def sub(self):
       return self.a-self.b
    def mul(self):
        return self.a*self.b
    def div(self):
        if self.b!=0:
            return self.a/self.b
        else:
            return "cannot be divided by zero" 
       
           
                

    def calculate_all(self):
        print(f"addition a and b:{self.add()}")  
        print(f"sub a and b:{self.sub()}")  
        print(f"multiply a and b:{self.mul()}") 
        print(f"division a and b:{self.div()}")                                 
                  

c1=calculator(40,30)
c1.calculate_all()

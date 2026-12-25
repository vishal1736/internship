#Create a class Temperature with a Celsius value.Add a method to convert it to Fahrenheit
class Temperature:
    def __init__(self,temp:float):
        self.temp=temp
    def fahrenheit(self):
        return  (self.temp * 9/5) + 32   

t=Temperature(23.1)
print(f"Temperature with a Celsius to convert it to Fahrenhei:{t.fahrenheit()}")  

        
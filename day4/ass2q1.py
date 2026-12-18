#Q1. Write a function show_details() that accepts name, age, and city as arguments. 
#Display all details. 
#If age is less than 18, print "Minor". 
#If age is between 18 and 59, print "Adult". 
#If age is 60 or above, print "Senior Citizen". 
#Convert the city name to uppercase before displaying it.

name=input("enter name:")
age=int(input("enter age: "))
city=input("enter city: ")

def show_details(name,age,city):
    print("name:",name)
    print("age:",age)
    print("city:",city.upper())

show_details(name,age,city);

if age<18:
    print("minor")
elif (age>=18 and age<=59 ): 
    print("adult")
else:    
    print("senior citizen")   
 
    
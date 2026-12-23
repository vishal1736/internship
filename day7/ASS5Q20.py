#Q20.
#Given a list of numbers, use 
#filter()
 #to select numbers greater than 10, then use 
#map()
 #to double them
numbers = [1, 2, 30, 40, 50, 60, 7, 80, 90, 10]
greater= lambda num: num>10
new_list=list(filter(greater,numbers))
print(f"list:{numbers}")
print(f"greater numbers list is:{new_list}")

double=lambda n:n*2
double_list=list(map(double,new_list))
print(f"list:{new_list}")
print(f"square list:{double_list}")
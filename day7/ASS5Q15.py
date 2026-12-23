#Q15.Use filter()to extract positive numbers from a list
numbers = [-1, -20, 30, 40, -50, 60, 70, -80, 90, -10]
positive= lambda num: num>0
new_list=list(filter(positive,numbers))
print(f"list:{numbers}")
print(f" numbers positive than 50 from a list:{new_list}")
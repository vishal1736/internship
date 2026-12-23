#Q13.Use filter() to extract numbers greater than 50 from a list
numbers = [100, 20, 300, 40, 50, 60, 70, 80, 90, 10]
greater= lambda num: num>50
new_list=list(filter(greater,numbers))
print(f"list:{numbers}")
print(f" numbers greater than 50 from a list:{new_list}")
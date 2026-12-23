#Q11.Use filter()to create a list of even numbers from a given list
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even= lambda num: num%2==0
new_list=list(filter(even,numbers))
print(f"list:{numbers}")
print(f"even numbers list is:{new_list}")
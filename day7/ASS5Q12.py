#Q12.Use filter()to create a list of odd numbers from a given list
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
odd= lambda num: num%2!=0
new_list=list(filter(odd,numbers))
print(f"list:{numbers}")
print(f"odd numbers list is:{new_list}")
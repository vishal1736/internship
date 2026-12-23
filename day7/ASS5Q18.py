#Q18.From a list of numbers, use filter()to select even numbers, then use map() to square them
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even= lambda num: num%2==0
new_list=list(filter(even,numbers))
print(f"list:{numbers}")
print(f" numbers greater than 50 from a list:{new_list}")

square=lambda n:n**2
square_list=list(map(square,new_list))
print(f"list:{new_list}")
print(f"square list:{square_list}")
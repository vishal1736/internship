#list to be used in the question
#numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
#Q1.Use map() to create a new list containing the square of each number from a given list
def fun():
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    square=lambda n:n**2
    square_list=list(map(square,numbers))
    print(f"list:{numbers}")
    print(f"square list:{square_list}")
fun()
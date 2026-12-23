#Q2.Use map() to convert a list of integers into a list of strings
##numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
def fun():
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    list_of_strings=list(map(str,numbers))
    print(f"list:{numbers}")
    print(f"list_of strings:{list_of_strings}")
fun()    



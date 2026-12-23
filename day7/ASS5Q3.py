#Q3.Use map() to multiply each element of a list by 10
def fun():
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    no= lambda num: num*10
    new_list=list(map(no,numbers))
    print(f"list:{numbers}")
    print(f"after multiplication:{new_list}")
fun() 
#Q8.Use map()to add 5 to every element in a list
def fun():
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    no= lambda num: num+10
    new_list=list(map(no,numbers))
    print(f"list:{numbers}")
    print(f"after addn:{new_list}")
fun() 
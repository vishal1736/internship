#Use map()to calculate the cube of each number in a list
def fun():
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    cube= lambda num: num**3
    new_list=list(map(cube,numbers))
    print(f"list:{numbers}")
    print(f"cube is:{new_list}")
fun() 
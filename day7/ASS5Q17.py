#Q17.Given a list of numbers, use filter()to keep only multiples of 5
def fun():
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    no= lambda num: num%5==0
    multiple_of_5=list(filter(no,numbers))
    print(f"list:{numbers}")
    print(f"after addn:{multiple_of_5}")
fun() 
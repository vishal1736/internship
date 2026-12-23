#Q4.Given a list of temperatures in Celsius, use map() to convert them to Fahrenheit.Formula: F = (C × 9/5) + 32
def fun():
    temp = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    Fahrenheit= lambda temp: (temp * 9/5) + 32
    new_list=list(map(Fahrenheit,temp))
    print(f"list:{temp}")
    print(f"temp in fahrenheit:{new_list}")
fun() 
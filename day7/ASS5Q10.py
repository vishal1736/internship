#Q10.Given a list of prices, use map()to apply a 10% discount to each price
def fun():
    numbers = [100, 200, 300, 400, 500]
    dis=lambda n:n*0.10
    new_list=list(map(dis,numbers))
    print(f"list:{numbers}")
    print(f"square list:{new_list}")
fun()
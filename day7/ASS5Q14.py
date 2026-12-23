#Q14.Given a list of strings, use filter() to keep only strings with length greater than 4
def fun():
    NAMES=["vishal","shreyash","manthan","raiy","verm"]
    greater=lambda x:len(x)>4
    length= list(filter(greater,NAMES))
    print(f"list:{NAMES}")
    print(f"length > 4 of each string in a list of names:{length}")
fun()    
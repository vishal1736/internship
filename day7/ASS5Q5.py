#Q5.Use map() to find the length of each string in a list of names
def fun():
    NAMES=["vishal","shreyash","manthan","raiyan","verma"]
    length= list(map(len,NAMES))
    print(f"list:{NAMES}")
    print(f"length of each string in a list of names:{length}")
fun()    
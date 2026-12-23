#Q16.Use filter()to remove empty strings from a list
def fun():
    NAMES=["vishal","shreyash","","",""]
    result= list(filter(None,NAMES))
    print(f"list:{NAMES}")
    print(f"remove empty string:{result}")
fun()    

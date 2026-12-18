#Q13. Write a function that takes a number and returns the count of digits in the number
def  count(n):
    return  len(str(abs(n)))
n=int(input("enter  no: "))  
res=count(n)
print("count is:",res)
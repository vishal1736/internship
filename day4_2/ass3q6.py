#Q6. Write a function that takes a number and returns:
#"Positive"
# if the number is positive
#"Negative"
# if the number is negative
#"Zero"
# if the number is zero
def fun(a):
    if a>0:
        return "+"
    elif a<0:
        return "-"
    else:
        return "zero"
a=int(input("enter no: "))   
res=fun(a)
print(res)    
    
    
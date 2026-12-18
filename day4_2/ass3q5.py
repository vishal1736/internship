#Q5. Write a function that takes three numbers and returns the largest number.
def largest(a,b,c):
    if(a>b and a>c):
        return a
    elif (b>a and b>c):
        return b
    else:
        return c
a=int(input("enter 1 no: "))    
b=int(input("enter 2 no: "))    
c=int(input("enter 3 no: ")) 
res=largest(a,b,c)  
print("largest is:",res) 
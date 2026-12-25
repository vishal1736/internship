#Q2. Write a function that takes a number as input and returns whether the number is even or odd
def even_odd(num):
    
    if (num%2==0):
        return "no is even"
    else:
        return "no is odd"
num=int(input("enter num:"))
res=even_odd(num)
print(num,res)

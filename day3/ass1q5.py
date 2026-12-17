#5] Write a Python function to find the maximum of three numbers.
a=input("enter 1 no: ")
b=input("enter 2 no: ")
c=input("enter 3 no: ")

def max(a,b,c):
    if a>=b and a>=c:
        print(a)
    elif b>=a and b>=c:
        print(b)
    else:
        print(c)

print("maximum number: ")
max(a,b,c)  
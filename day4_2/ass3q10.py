#Q10. Write a function that takes three sides of a triangle and returns whether the triangle is valid
def tri_valid(a,b,c):
    if (a+b)>c and (a+c)>b and (b+c)>a:
        return "triangle is valid"
    else:
        return "triangle is not valid"
a=int(input("enter 1 no: "))    
b=int(input("enter 2 no: "))    
c=int(input("enter 3 no: ")) 
res=tri_valid(a,b,c)
print(res)    


#Q3. Write a function that takes a number and returns its square and cube.
def s_c(a):
    square=a**2
    cube=a**3
    return square,cube
a=int(input("enter num:"))
square,cube=s_c(a)
print("square and cube:",square)
print(" cube:",cube)
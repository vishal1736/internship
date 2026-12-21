#Q5. Write a program to find the smallest element in a list without using min()
def fun():
    list1=[55,44,33,22,11]
    smallest=list1[0]
    for i in range(0,5):
        if list1[i]<smallest:
            smallest=list1[i]
    print("the smallest element in a list:",smallest)         
fun()     

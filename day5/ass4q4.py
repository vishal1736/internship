#Q4. Write a program to find the largest element in a list without using max()
def fun():
    list1=[11,22,33,44,55]
    largest=list1[0]
    for i in range(0,5):
        if list1[i]>largest:
            largest=list1[i]
    print("the largest element in a list:",largest)         
fun()        
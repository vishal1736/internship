#Q7. Write a program to count how many odd numbers are present in a list.
def fun():
    list1=[1,3,5,9,4]
    count=0
    for i in range(0,5):
        if list1[i]%2!=0:
            count+=1
    print("even numbers present in a list:",count)         
fun()     

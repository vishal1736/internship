#Q6. Write a program to count how many 
def fun():
    list1=[2,4,6,8,10]
    count=0
    for i in range(0,5):
        if list1[i]%2==0:
            count+=1
    print("even numbers present in a list:",count)         
fun()     


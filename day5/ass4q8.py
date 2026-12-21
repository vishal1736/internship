#Q8. Write a program to count positive and negative numbers in a li
list1=[1,-3,5,-9,4]
pos=0
neg=0

for i in range(0,5):
    if list1[i]>0:
        pos+=1
    elif list1[i]<0:
        neg+=1
         
print("positive numbers count in a list:",pos)
print("positive numbers count in a list:",neg)


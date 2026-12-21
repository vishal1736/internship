#Q18. Write a program to remove duplicate elements from a list.
list=[4,5,3,1,1]
new_list=[]
for i in list:
    if i not in new_list:
        new_list.append(i)
print(new_list)        
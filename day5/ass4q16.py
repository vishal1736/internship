#16. Write a program to find common elements between two lists.
list1=[1,2,3,4,5]
list2=[4,5,3,1,2]
common=[]
for i in list1:
    if i in list2 :
        common.append(i)
print("common elements are:",common)
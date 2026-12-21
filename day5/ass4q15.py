#Q15. Write a program to remove all occurrences of a given element from a list.
list=[10,11,12,11,10,15]
print(f"list:{list}")
i=int(input("enter element"))
while i in list:
    list.remove(i)
print(f"after removal:",list)


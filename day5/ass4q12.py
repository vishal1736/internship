#12. Write a program to create a new list containing only numbers greater than 10.
list=[10,11,12,13,14,15]
new_list=[]
for i in range(0,len(list)):
    if (list[i]>10):
      new_list.append(list[i])
print(f"new list:{new_list}")      
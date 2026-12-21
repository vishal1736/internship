#Q11. Write a program to create a new list containing only even numbers from an existing list
list=[11,22,33,44,66,42,12,16,20]
even_list=[]
for i in range(0,len(list)):
    if list[i]%2==0:
      even_list.append(list[i])
print(f"new list:{even_list}")      
 
        



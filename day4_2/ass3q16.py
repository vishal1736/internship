#Q16. Write a function that takes a list of numbers and returns the sum of all even numbers.
def sum(num):
    total=0
    for i in range(len(num)):
        if num[i]%2==0:
            total=total+num[i]
    return total
data=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22] 
print("sum of even is:",sum(data))       
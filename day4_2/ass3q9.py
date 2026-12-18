#Q9. Write a function that takes age as input and returns whether the person is eligible to vote.
def vote(age):
    if age>18:
        return "elgible to vote"
    else:
        return "not elgible" 
age=int(input("enter age: "))   
res=vote(age)
print(res)  
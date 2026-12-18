#Q15. Write a function that takes a number and returns whether it is a palindrome.
def palindrome(n):
    if n<0:
        return False
    return str(n)==str(n)[::-1]
n=int(input("enter  no: "))  
res=palindrome(n) 
print("palindrome is:",res) 
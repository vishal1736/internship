#Q12. Write a function that takes a number and returns its factorial
def  fact(n):
   fact=1

   for i in range(1 ,n + 1):
      fact*= i

   return fact
n=int(input("enter  no: "))    
print(f"factorial is :{fact(n)}")
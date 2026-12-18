#Q11. Write a function that takes a numbernand returns the sum of numbers from 1 to n.
def  sum_numbers(n):
   total=0

   for i in range(1 ,n + 1):
      total = total+i

   return total
n=int(input("enter  no: "))    
print(f"sum from 1 to n nos is :{sum_numbers(n)}")
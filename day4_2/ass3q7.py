#7. Write a function that takes a year as input and returns whether it is a leap year.
def leap(year):
    if (year%4==0) and (year%100!=0) or (year%400==0):
        return  "leap year"
    else:
        return "not leap year"
year=int(input("enter year: "))
res= leap(year)
print(year,res)  
#Q8. Write a function that takes marks as input and returns the grade:
def fun(marks):
    if marks >= 90:
        return "grade A"
    elif marks >= 75:
        return "grade B"
    elif  marks >= 50:
        return "grade C"
    else:
        return "grade F"
marks=int(input("enter marks: "))
res=fun(marks)
print("result is:",res)
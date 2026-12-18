#Q3. Write a function student_result(name, marks) that accepts student name and marks and 
#prints whether the student has passed. Consider marks ≥ 40 as passing.
student_name=input("enter student name:")
marks=int(input("enter marks: "))

def student_result():
    if marks>=40:
        print("pass")
    else:
        print("fail")
student_result();            
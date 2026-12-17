#10] The marks obtained by a student in 3 different subjects are input by the user. Your 
#program should calculate the average of subjects and display the grade. The student 
#gets a grade as per the following rules: 
#Average Grade 
#90-100 A 
#80-89 B 
#70-79 C 
#60-69 D 
#0-59 F
s1=float(input("enter marks for s1: "))
s2=float(input("enter marks for s2: "))
s3=float(input("enter marks for s3: "))

avg=float((s1+s2+s3)/3)
print("avg is:",avg)
if (avg>=90 and avg<=100):
    print("grade A")
elif (avg>=80 and avg<=89):
    print("grade B")
elif (avg>=70 and avg<=79):
    print("grade C")
elif (avg>=60 and avg<=69):
    print("grade D")
else:
    print("grade F")        
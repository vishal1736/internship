#4. Unique Student Attendance 
#• Create two sets representing students attending classes on 
#Monday and Tuesday. 
#• Find students who attended both days. 
#• Find students who attended only Monday. 
#• Find students who attended only Tuesday.
def fun1():
    monday_students = {"Vishal","raiyan","shreyash","verma"}
    tuesday_students = {"verma","mulani","kartik","shreyash"}
    if monday_students.intersection(tuesday_students):
        print(f"students who attended both days: {monday_students.intersection(tuesday_students)}")
    else:
        print("no student attended both days")

    if monday_students.difference(tuesday_students):
        print(f"students who attended only Monday: {monday_students.difference(tuesday_students)}")
    else:
        print("no student attended only Monday")
 
    if tuesday_students.difference(monday_students):
        print(f"students who attended only tuesday: {tuesday_students.difference(monday_students)}")
    else:
        print("no student attended only tuesday")

fun1()



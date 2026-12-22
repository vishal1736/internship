#1. Student Information 
#• Create a dictionary containing a student's name, age, roll 
#number, and marks. 
#• Display all the details. 
#• Update the student's marks. 
#• Add a new key called grade. 
def fun1():
    # empty dictionary using {}
    e1 = {}

    # empty dictionary using dict()
    e1 = dict()

    #Create a person dictionary with key-value pairs
    stu_info = {
        "student name":"raiyan mulani",
        "age":20,
        "roll_no":85,
        "marks":47
    }
    print(f" student's name: {stu_info['student name']} ")
    print(f"AGE : {stu_info['age']} ")
    print(f"roll no: : {stu_info['roll_no']} ")
    print(f"marks : {stu_info['marks']} ")

    stu_info["marks"]=94
    stu_info["grade"]="A"
    print(f" student's name: {stu_info['student name']} ")
    print(f"AGE : {stu_info['age']} ")
    print(f"roll no: : {stu_info['roll_no']} ")
    print(f"marks : {stu_info['marks']} ")
    print(f"grade : {stu_info['grade']} ")
    
fun1()
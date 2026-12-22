#3. Student Marks Management System 
#• Store student names and their marks in a dictionary. 
#• Add new students. 
#• Search for a student. 
#• Update marks. 
#• Delete a student. 
#• Display the topper.
def fun1():
    # empty dictionary using {}
    e1 = {}

    # empty dictionary using dict()
    e1 = dict()

    #Create a person dictionary with key-value pairs
    stu_info = {
        "Vishal":70,
        "raiyan":35,
        "shreyash":80,
        "manthan":69
    }
    print("student details:")
    for name in stu_info:
        print(f" student's name: {stu_info[name]} ")
      
     
    stu_info["verma"]=99
    stu_info["mulani"]=93
    stu_info["kartik"]=92
    stu_info["verma"]=90
    print("after updating student details:")
    for name in stu_info:
        print(f" {name} : {stu_info[name]} ")
       
    search_name=input("enter student name to search:")
    if search_name in stu_info:
        print(f"{search_name} is found in list with its marks {stu_info[search_name]}")
    else:
        print(f"{search_name} not found in list")    
    stu_info["Vishal"]=85
    stu_info["raiyan"]=45
    stu_info["shreyash"]=66
    stu_info["manthan"]=34    
    stu_info["verma"]=45
    stu_info["mulani"]=90
    stu_info["kartik"]=94
    

    print("after updated marks")
    print("after updating student details:")
    for name in stu_info:
        print(f" {name} : {stu_info[name]} ")
           
    
    delete_name=input("enter name to delete:")
    if delete_name in stu_info:
        del stu_info[delete_name]
        print("{delete_name} is deleted ")

    topper_name=(max(stu_info.values()))  
    for name in stu_info:
        if stu_info[name]==topper_name:
            print(f"topper is {name}:{stu_info[name]}")


fun1()
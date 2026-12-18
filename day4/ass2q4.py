#Q4. Employee Salary Calculator 
#Write a function calculate_salary() without any parameters.
def  calculate_salary():
    basic=float(input("enter basic salary: "))
    HRA=basic*0.20
    DA=basic*0.10
    gross_salary=basic+HRA+DA

    if (gross_salary > 50000):
        bonus=gross_salary*0.5
    else:
        bonus=gross_salary*0.2
    final_salary=gross_salary+bonus 

    print("basic sal:",basic)
    print("gross salary",gross_salary)
    print("bonus",bonus)
    print("final salaru:",final_salary)
    
calculate_salary();
    
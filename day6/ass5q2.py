#2. Product Inventory 
#• Create a dictionary containing product names and quantities. 
#• Allow the user to purchase products. 
#• Reduce the available quantity. 
#0• Display products that are out of stock.

def fun1():
    e1={}

    e1=dict()


    Inventory = {
            "apple":5,
            "mango":10,
            "orange":7,
            "banana":6
    }
    print("inventory details:")
    print(f"apple fruit : {Inventory['apple']} ")
    print(f"mango fruit : {Inventory['mango']} ")
    print(f"orange fruit : {Inventory['orange']} ")
    print(f"banana fruit : {Inventory['banana']} ") 

    item=input("enter item to purchase:")
    if item in Inventory:
        qty=int(input("enter qty of item :"))
        if qty in range (1,11):
            Inventory[item]-=qty
            print(f"{item} is purchased")
        else:
            print(f"{item} is out of stock")
    else:
        print(f"{item} is not purchased")  

    print("-"*80)          
    print("updated inventory details:")
    print(f"apple fruit : {Inventory['apple']} ")
    print(f"mango fruit : {Inventory['mango']} ")
    print(f"orange fruit : {Inventory['orange']} ")
    print(f"banana fruit : {Inventory['banana']} ") 

    print(f"out of stock details:")
    for item in Inventory:
        if Inventory[item]==0:
            print(f"item is out of stock")   
fun1()
    


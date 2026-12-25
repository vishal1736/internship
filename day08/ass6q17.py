#Q17.
#Create a class 
#Item
 #with name and price.
#Create a class 
#Cart
# that contains multiple items.
#Add a method to calculate total price
class Item:
    def __init__(self,name,price):
        self.name=name
        self.price=price
        

    def print_Item_details(self):
        print(f"Item name:{self.name}") 
        print(f"Item price:{self.price}") 


class cart:
    def __init__(self,Item1,Item2,Item3):
        self.Item1=Item1
        self.Item2=Item2
        self.Item3=Item3
     


    def display(self): 
        self.Item1.print_Item_details()    
        self.Item2.print_Item_details()
        self.Item3.print_Item_details()    

    def calculate_total_price(self):
        total=0
        for i in (self.Item1,self.Item2,self.Item3):
            total=total+i.price
        print(f"total price:{total}")    


      
a=Item("i1",4000)
b=Item("i2",7000)
c=Item("i3",9000)

p=cart(a,b,c)
p.display()
p.calculate_total_price()
        
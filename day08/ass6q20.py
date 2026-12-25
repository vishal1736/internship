#Q20.
#Create a class 
#Product
# with name and price.
#Create a class 
#Order
 #that contains multiple products.
#Add a method to calculate the total order amount
class product:
    def __init__(self,name,price):
        self.name=name
        self.price=price
        

    def print_product_details(self):
        print(f"product name:{self.name}") 
        print(f"product price:{self.price}") 


class order:
    def __init__(self,product1,product2,product3):
        self.product1=product1
        self.product2=product2
        self.product3=product3
     


    def display(self): 
        self.product1.print_product_details()    
        self.product2.print_product_details()
        self.product3.print_product_details()    

    def calculate_total_price(self):
        total=0
        for i in (self.product1,self.product2,self.product3):
            total=total+i.price
        print(f"total price:{total}")    


      
a=product("i1",4000)
b=product("i2",7000)
c=product("i3",9000)

p=order(a,b,c)
p.display()
p.calculate_total_price()
        
#Q19.
#Create a class 
#Player
# with name.
#Create a class 
#Team
 #that contains multiple players.
#Add a method to display team members
class Player:
    def __init__(self,name):
        self.name=name
      
        

    def print_Player_details(self):
        print(f"Player name:{self.name}") 
      


class cart:
    def __init__(self,Player1,Player2,Player3,Player4):
        self.Player1=Player1
        self.Player2=Player2
        self.Player3=Player3
        self.Player4=Player4
     


    def display(self): 
        self.Player1.print_Player_details()    
        self.Player2.print_Player_details()
        self.Player3.print_Player_details() 
        self.Player4.print_Player_details()    
        


      
a=Player("shreyash")
b=Player("manthan")
c=Player("raiyan")
d=Player("vishal")
p=cart(a,b,c,d)
p.display()
        
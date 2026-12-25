#Q7.Create a class BankAccount with:account numberbalanceAdd methods to deposit and withdraw money.
class BankAccount:
    def __init__(self,account:int,balance:float):
        self.account=account
        self.balance=balance
    
    def print_details(self):
        print(f"account no:{self.account}")
        print(f"account balance:{self.balance}")
    
    def deposit(self,amount):
        self.balance+amount
        print(f"amount deposit:{amount}")    
        

    def withdrawl(self,amount):
        self.balance-=amount
        print(f"amount withdrawn:{amount}")    

    def display(self):
        print(f"account no:{self.account}")
        print(f"account balance:{self.balance}")

b1=BankAccount(144,10000)
b1.print_details()
b1.deposit(5000)
b1.withdrawl(2000)
b1.withdrawl(1700)
b1.display()

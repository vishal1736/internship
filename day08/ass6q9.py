#Create value class Counter with value value starting at 0.Add methods to:
#increment
#decrement
#display value
class Counter:
    def __init__(self):
        self.value=0
    def increment(self):
        self.value+=1
       
    def decrement(self):
        self.value-=1
      
    def display(self):
        print(f"counter value:", self.value)

c=Counter()
c.increment()
c.increment()
c.decrement()
c.display()
        
        
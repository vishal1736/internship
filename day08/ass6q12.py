#Create a class Authorwith name.Create a class Book that has an Authorobject.Display book and author details.
class author:
    def __init__(self,name):
        self.name=name

    def print_author_name(self):
        print(f"author name:{self.name}") 

class book():
    def __init__(self,title:str,author):
        self.title=title
        self.author=author

    def display(self): 
        print(f"title of book:{self.title}") 
        self.author.print_author_name()
a=author("joseph murphy")
b=book("power of your subconscious mind",a)
b.display()


#Q10.Create a class Book with title and author.Add a method to display book details.
class book:
    def __init__(self,title:str,author:str):
        self.title=title
        self.author=author
    def display_book_details(self):
        print(f"title of book:{self.title}")
        print(f"author of book :{self.author}")
        
b=book("power of your subconscious mind","joseph murphy")
b.display_book_details()    
from itertools import count


class Book:
        def __init__(self, book_id, title, author, is_issued = False):
            self.book_id = book_id
            self.title = title
            self.author = author
            self.is_issued = is_issued

        def display(self):
         print("Book ID:", self.book_id)
         print("Title:", self.title)
         print("Author:", self.author)
         print("Issued:", "Yes" if self.is_issued else "No")



class Library:
    def __init__(self):
        self.books = []
    
    def add_book(self, book):
        for b in self.books:
            if b.book_id == book.book_id:
                print("Book with ID", book.book_id, "already exists.")
                return 
        self.books.append(book)
        print("Book added successfully.")   
            
    
    
    
    def display_books(self):
        if not self.books:
            print("No books found.")
            return
    
        for book in self.books:
         book.display()


    
    
    def search_book(self, book_id):
        for book in self.books:
            if book.book_id == book_id:

             return book 
            
        return None

    
    
    
    def update_book(self,  book_id, title = None , author = None):
        book = self.search_book(book_id)
        if book is None:
         print("Book with ID", book_id, "not found.")
         return
        if title is not None:
            book.title = title
        
        if author is not None:
            book.author = author
        print("Book with ID", book_id, "has been updated.")

    
    
    
    def delete_book(self, book_id):
        book = self.search_book(book_id)
        if book is None:
            print("Book with ID", book_id, "not found.")
            return
        self.books.remove(book)
        print("Book with ID", book_id, "has been deleted.")



    def issue_book(self, book_id):
        book = self.search_book(book_id)
        if book is None:
            print("Book with ID", book_id, "not found.")
            return
        if book.is_issued:
            print("Book with ID", book_id, "is already issued.")
            return
        book.is_issued = True
        print("Book with ID", book_id, "has been issued.")


    def return_book(self,book_id):
     book = self.search_book(book_id)
     if book is None:
        print("Book with ID", book_id, "not found.")
        return
     if not book.is_issued:
        print("Book with ID", book_id, "is not currently issued.")
        return
     book.is_issued = False
     print("Book with ID", book_id, "has been returned.")


    def count_books(self):
        count = len(self.books)
        return count 
    issued_count = sum(1 for book in self.books if book.is_issued)
    available_count = count - issued_count


library = Library()

b1 = Book(100, "The Great Gatsby", "F. Scott Fitzgerald")
b2 = Book(101, "To Kill a Mockingbird", "Harper Lee")
b3 = Book(102, "harry potter", "Jk Rolling")
b4 = Book(103, "21 Lessons for the 21st Century", "Yuval Noah Harari")

library.add_book(b1)
library.add_book(b2)
library.add_book(b3)
library.add_book(b4)

library.issue_book(102)
library.issue_book(102)
library.issue_book(107)

"""
library.display_books()

library.update_book(101, title = "To Kill a Mockingbird (Updated Edition)")
library.display_books()

library.delete_book(100)
library.display_books()"""

library.return_book(102)

print("\nlibrary after returning books:")
library.display_books()


book = library.search_book(103)
if book:
    print("Book found:")
    book.display()
else:
    print("Book not found.")
book = library.search_book(999)
if book:
    print("Book found:")
    book.display()
else:
    print("Book not found.")



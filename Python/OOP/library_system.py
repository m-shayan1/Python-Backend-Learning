# Simple library system using classes

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_borrowed = False


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def borrow_book(self, title):
        for book in self.books:
            if book.title == title and not book.is_borrowed:
                book.is_borrowed = True
                print(f"You borrowed '{title}'.")
                return
        print(f"'{title}' is not available.")

    def show_books(self):
        for book in self.books:
            status = "Borrowed" if book.is_borrowed else "Available"
            print(f"- {book.title} by {book.author} ({status})")


library = Library()
library.add_book(Book("Python Basics", "John"))
library.add_book(Book("Learning SQL", "Sara"))

library.show_books()
library.borrow_book("Python Basics")
library.borrow_book("Python Basics")
library.show_books()

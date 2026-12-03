'''
Simple Book Management System

- Lets the user add, remove, and search for books
- Commands the user can type:
    - ADD title, author     -> e.g. ADD The Great Gatsby, F. Scott Fitzgerald
    - REMOVE title
    - SEARCH title
- Keep a list of books, each book is a dictionary: {"title": ..., "author": ...}
- ADD    : check if the book already exists before adding
- REMOVE : check that the book is in the list before removing
- SEARCH : found -> print "Book found: title by author"
           not found -> print "Book not found"
- Wrong command format -> print
  "Invalid input. Please use ADD, REMOVE, or SEARCH followed by the book title and author."
'''

class Library:
    def __init__(self):
        self.books = []

    def find(self, title):
        for book in self.books:
            if book["title"] == title:
                return book
        return None

    def add(self, title, author):
        if self.find(title):
            print("Book already exist!")
        else: 
            self.books.append({"title": title, "author": author})
            print(f"Book added: {title} by {author}")

    def remove(self, title):
        book = self.find(title)
        if book:
            self.books.remove(book)
            print(f"Book removed: {title}")
        else:
            print("Book not in the list")

    def search(self, title):
        book = self.find(title)
        if book:
            print(f"Book found: {book["title"]} by {book["author"]}")
        else:
            print("Book not found")

library = Library()
error_msg = "Invalid input"

while True:
    entry = input("Enter command: ")
    parts = entry.split(" ", 1)

    if len(parts) < 2:
        print(error_msg)
        continue

    action = parts[0].upper()
    details = parts[1].strip() #remove spaces

    if action == "ADD":
        if "," not in details:
            print(error_msg)
            continue
        title, author = details.split(",", 1)
        library.add(title.strip(), author.strip())
    elif action == "REMOVE":
        library.remove(details)
    elif action == "SEARCH":
        library.search(details)
    else:
        print(error_msg)
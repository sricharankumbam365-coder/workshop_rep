class Book:
    def __init__(self, title): self.title = title
class Borrower:
    def __init__(self, name): self.name = name
class Transaction:
    def __init__(self, book, borrower):
        print(f"{borrower.name} borrowed {book.title}")

b = Book("Python")
br = Borrower("Alice")
t = Transaction(b, br)

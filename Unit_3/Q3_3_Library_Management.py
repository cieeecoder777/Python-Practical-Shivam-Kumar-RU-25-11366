# Name: Shivam Kumar
# Roll Number: RU-25-11366
# Unit: 3
# Question Number: 3.3

from datetime import date

class Book:
    def __init__(self, isbn, title, author):
        self.isbn, self.title, self.author = isbn, title, author
        self.available = True

    @staticmethod
    def valid_isbn(isbn):
        return isbn.isdigit() and len(isbn) in (10, 13)

class Member:
    def __init__(self, name):
        self.name = name
        self.borrowed = []
        self.fine = 0

class Library:
    loan_days = 14

    def __init__(self):
        self.books = []
        self.log = []

    @classmethod
    def set_loan_days(cls, days):
        cls.loan_days = days

    def add_book(self, book):
        if Book.valid_isbn(book.isbn):
            self.books.append(book)
        else:
            print("Invalid ISBN")

    def search(self, text):
        return [b for b in self.books if text.lower() in b.title.lower()
                or text.lower() in b.author.lower()]

    def issue(self, book, member):
        if book.available and len(member.borrowed) < 3:
            book.available = False
            member.borrowed.append((book, date.today()))
            self.log.append("Issued: " + book.title)
            print("Issued successfully")
        else:
            print("Book unavailable or borrowing limit reached")

    def return_book(self, book, member, days_late=0):
        for item in member.borrowed:
            if item[0] == book:
                member.borrowed.remove(item)
                book.available = True
                member.fine += max(0, days_late) * 5
                self.log.append("Returned: " + book.title)
                print("Fine:", member.fine)
                return
        print("This book was not borrowed by the member")

library = Library()
member = Member("Student")
library.add_book(Book("1234567890", "Python Basics", "John Smith"))
library.add_book(Book("1234567890123", "Learning OOP", "Jane Doe"))

while True:
    print("\n1.Search 2.Issue first matching book 3.Return borrowed book 4.Show log 0.Exit")
    ch = input("Choice: ")
    if ch == "1":
        for b in library.search(input("Title/author: ")):
            print(b.title, "-", b.author, "Available:", b.available)
    elif ch == "2":
        results = library.search(input("Book title/author: "))
        if results: library.issue(results[0], member)
        else: print("Book not found")
    elif ch == "3":
        if member.borrowed:
            library.return_book(member.borrowed[0][0], member, int(input("Days late: ")))
        else: print("No borrowed books")
    elif ch == "4":
        print(library.log)
    elif ch == "0":
        break
    else:
        print("Invalid choice")

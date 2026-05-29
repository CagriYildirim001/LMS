from abc import ABC, abstractmethod


# Abstract class for polymorphism
class Displayable(ABC):

    @abstractmethod
    def display_info(self):
        pass


# Book class
class Book(Displayable):

    def __init__(self, book_id, title, author, copies):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.copies = copies

    def display_info(self):
        return (
            f"Book ID: {self.book_id} | "
            f"Title: {self.title} | "
            f"Author: {self.author} | "
            f"Copies: {self.copies}"
        )


# Member class
class Member(Displayable):

    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.borrowed_books = []
        self.history = []

    def borrow_book(self, book):

        if book.book_id not in self.borrowed_books:
            self.borrowed_books.append(book.book_id)
            self.history.append(f"Borrowed: {book.title}")

    def return_book(self, book):

        if book.book_id in self.borrowed_books:
            self.borrowed_books.remove(book.book_id)
            self.history.append(f"Returned: {book.title}")
        else:
            raise ValueError("This member did not borrow this book.")

    def display_info(self):
        return (
            f"Member ID: {self.member_id} | "
            f"Name: {self.name} | "
            f"Borrowed Books: {self.borrowed_books}"
        )


# Library class
class Library:

    def __init__(self):
        self.books = {}
        self.members = {}

    # Add book
    def add_book(self, book):

        if book.book_id in self.books:
            raise ValueError("Book ID already exists.")

        self.books[book.book_id] = book

    # Remove book
    def remove_book(self, book_id):

        if book_id not in self.books:
            raise ValueError("Book not found.")

        del self.books[book_id]

    # Update book
    def update_book(self, book_id, title=None, author=None, copies=None):

        if book_id not in self.books:
            raise ValueError("Book not found.")

        book = self.books[book_id]

        if title:
            book.title = title

        if author:
            book.author = author

        if copies is not None:
            book.copies = copies

    # Display books
    def display_books(self):

        for book in self.books.values():
            print(book.display_info())

    # Add member
    def add_member(self, member):

        if member.member_id in self.members:
            raise ValueError("Member ID already exists.")

        self.members[member.member_id] = member

    # Remove member
    def remove_member(self, member_id):

        if member_id not in self.members:
            raise ValueError("Member not found.")

        del self.members[member_id]

    # Update member
    def update_member(self, member_id, name=None):

        if member_id not in self.members:
            raise ValueError("Member not found.")

        if name:
            self.members[member_id].name = name

    # Display members
    def display_members(self):

        for member in self.members.values():
            print(member.display_info())

    # Issue book
    def issue_book(self, book_id, member_id):

        if book_id not in self.books:
            raise ValueError("Book not found.")

        if member_id not in self.members:
            raise ValueError("Member not found.")

        book = self.books[book_id]
        member = self.members[member_id]

        if book.copies <= 0:
            raise ValueError("No copies available.")

        book.copies -= 1
        member.borrow_book(book)

    # Return book
    def return_book(self, book_id, member_id):

        if book_id not in self.books:
            raise ValueError("Book not found.")

        if member_id not in self.members:
            raise ValueError("Member not found.")

        book = self.books[book_id]
        member = self.members[member_id]

        member.return_book(book)
        book.copies += 1

    # Search books
    def search_books(self, keyword):

        keyword = keyword.lower()

        results = []

        for book in self.books.values():

            if (
                keyword in book.title.lower()
                or keyword in book.author.lower()
            ):
                results.append(book.display_info())

        return results
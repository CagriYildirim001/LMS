# Zealand Library Management System

## Description

This project is a Library Management System written in Python using Object-Oriented Programming (OOP).

The system can:

- Add books
- Remove books
- Update books
- Display books
- Add members
- Remove members
- Update members
- Issue books
- Return books
- Search books

The project demonstrates:

- Classes and Objects
- Inheritance
- Polymorphism
- Encapsulation
- Error Handling
- Unit Testing

---

# Classes

## Book Class

Stores information about books.

Attributes:

- book_id
- title
- author
- copies

Methods:

- display_info()

---

## Member Class

Stores information about library members.

Attributes:

- member_id
- name
- borrowed_books
- history

Methods:

- borrow_book()
- return_book()
- display_info()

---

## Library Class

Controls the entire system.

Methods:

- add_book()
- remove_book()
- update_book()
- display_books()
- add_member()
- remove_member()
- update_member()
- display_members()
- issue_book()
- return_book()
- search_books()

---

# Inheritance

The classes `Book` and `Member` inherit from the abstract class `Displayable`.

---

# Polymorphism

Both `Book` and `Member` use the method:

```python
display_info()
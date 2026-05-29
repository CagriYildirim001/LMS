import pytest

from library_system import Library, Book, Member


# Test adding book
def test_add_book():

    library = Library()

    book = Book(
        "Z001",
        "Python Programming at Zealand",
        "Carsten Jensen",
        5
    )

    library.add_book(book)

    assert "Z001" in library.books


# Test removing book
def test_remove_book():

    library = Library()

    book = Book(
        "Z001",
        "Python Programming at Zealand",
        "Carsten Jensen",
        5
    )

    library.add_book(book)

    library.remove_book("Z001")

    assert "Z001" not in library.books


# Test updating book
def test_update_book():

    library = Library()

    book = Book(
        "Z001",
        "Old Python Book",
        "Carsten Jensen",
        2
    )

    library.add_book(book)

    library.update_book(
        "Z001",
        title="Advanced Python at Zealand",
        author="Cagri Yildirim",
        copies=10
    )

    assert library.books["Z001"].title == "Advanced Python at Zealand"
    assert library.books["Z001"].author == "Cagri Yildirim"
    assert library.books["Z001"].copies == 10


# Test adding member
def test_add_member():

    library = Library()

    member = Member(
        "M001",
        "Cagri"
    )

    library.add_member(member)

    assert "M001" in library.members


# Test issue book
def test_issue_book():

    library = Library()

    book = Book(
        "Z001",
        "Python Programming at Zealand",
        "Carsten Jensen",
        5
    )

    member = Member(
        "M001",
        "Cagri"
    )

    library.add_book(book)
    library.add_member(member)

    library.issue_book("Z001", "M001")

    assert library.books["Z001"].copies == 4
    assert "Z001" in library.members["M001"].borrowed_books


# Test return book
def test_return_book():

    library = Library()

    book = Book(
        "Z001",
        "Python Programming at Zealand",
        "Carsten Jensen",
        5
    )

    member = Member(
        "M001",
        "Cagri"
    )

    library.add_book(book)
    library.add_member(member)

    library.issue_book("Z001", "M001")
    library.return_book("Z001", "M001")

    assert library.books["Z001"].copies == 5
    assert "Z001" not in library.members["M001"].borrowed_books


# Test no copies available
def test_issue_book_no_copies():

    library = Library()

    book = Book(
        "Z001",
        "Python Programming at Zealand",
        "Carsten Jensen",
        0
    )

    member = Member(
        "M001",
        "Cagri"
    )

    library.add_book(book)
    library.add_member(member)

    with pytest.raises(ValueError):

        library.issue_book("Z001", "M001")


# Test search functionality
def test_search_books():

    library = Library()

    book = Book(
        "Z001",
        "Python Programming at Zealand",
        "Carsten Jensen",
        5
    )

    library.add_book(book)

    results = library.search_books("Zealand")

    assert len(results) == 1
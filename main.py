from library_system import Library, Book, Member


def main():

    library = Library()

    # Example data
    library.add_book(
        Book(
            "Z001",
            "Python Programming at Zealand",
            "Carsten Jensen",
            5
        )
    )

    library.add_book(
        Book(
            "Z002",
            "Object Oriented Programming",
            "Cagri Yildirim",
            3
        )
    )

    library.add_member(
        Member(
            "M001",
            "Cagri"
        )
    )

    while True:

        print("\n========== ZEALAND LIBRARY SYSTEM ==========")

        print("1. Add Book")
        print("2. Remove Book")
        print("3. Update Book")
        print("4. Display Books")
        print("5. Add Member")
        print("6. Remove Member")
        print("7. Update Member")
        print("8. Display Members")
        print("9. Issue Book")
        print("10. Return Book")
        print("11. Search Book")
        print("12. Exit")

        choice = input("\nChoose an option: ")

        try:

            # Add Book
            if choice == "1":

                book_id = input("Enter Book ID: ")
                title = input("Enter Title: ")
                author = input("Enter Author: ")
                copies = int(input("Enter Number of Copies: "))

                new_book = Book(
                    book_id,
                    title,
                    author,
                    copies
                )

                library.add_book(new_book)

                print("Book added successfully.")

            # Remove Book
            elif choice == "2":

                book_id = input("Enter Book ID: ")

                library.remove_book(book_id)

                print("Book removed successfully.")

            # Update Book
            elif choice == "3":

                book_id = input("Enter Book ID: ")

                title = input("New Title: ")
                author = input("New Author: ")
                copies = int(input("New Copies: "))

                library.update_book(
                    book_id,
                    title,
                    author,
                    copies
                )

                print("Book updated successfully.")

            # Display Books
            elif choice == "4":

                library.display_books()

            # Add Member
            elif choice == "5":

                member_id = input("Enter Member ID: ")
                name = input("Enter Name: ")

                new_member = Member(
                    member_id,
                    name
                )

                library.add_member(new_member)

                print("Member added successfully.")

            # Remove Member
            elif choice == "6":

                member_id = input("Enter Member ID: ")

                library.remove_member(member_id)

                print("Member removed successfully.")

            # Update Member
            elif choice == "7":

                member_id = input("Enter Member ID: ")
                name = input("Enter New Name: ")

                library.update_member(member_id, name)

                print("Member updated successfully.")

            # Display Members
            elif choice == "8":

                library.display_members()

            # Issue Book
            elif choice == "9":

                book_id = input("Enter Book ID: ")
                member_id = input("Enter Member ID: ")

                library.issue_book(book_id, member_id)

                print("Book issued successfully.")

            # Return Book
            elif choice == "10":

                book_id = input("Enter Book ID: ")
                member_id = input("Enter Member ID: ")

                library.return_book(book_id, member_id)

                print("Book returned successfully.")

            # Search Book
            elif choice == "11":

                keyword = input("Search title or author: ")

                results = library.search_books(keyword)

                if results:

                    for result in results:
                        print(result)

                else:
                    print("No books found.")

            # Exit
            elif choice == "12":

                print("Exiting Zealand Library System...")
                break

            else:
                print("Invalid option.")

        except ValueError as error:
            print("Error:", error)


if __name__ == "__main__":
    main()
from src.book import Book
from src.borrower import Borrower
from src.library import Library

def safe_input(prompt, cast=str, default=None):
    try:
        val = input(prompt)
        if val == "" and default is not None:
            return default
        return cast(val)
    except Exception:
        return default

def main():
    library = Library()
    print("📚 Welcome to the Library Management System")

    while True:
        print("\n===== Menu =====")
        print("1. Add Book")
        print("2. Add Borrower")
        print("3. Borrow Book")
        print("4. Return Book")
        print("5. Search Books")
        print("6. View All Books")
        print("7. View Borrower Borrowed Books")
        print("8. Check Overdue")
        print("9. Exit")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            book = Book(
                title=input("Title: "),
                author=input("Author: "),
                isbn=input("ISBN: "),
                genre=input("Genre: "),
                quantity=int(input("Quantity: "))
            )
            library.add_book(book)
            print("✅ Book added/updated.")

        elif choice == "2":
            borrower = Borrower(
                name=input("Name: "),
                contact=input("Contact: "),
                membership_id=input("Membership ID: ")
            )
            if library.add_borrower(borrower):
                print("✅ Borrower added.")
            else:
                print("❌ ID already exists.")

        elif choice == "3":
            print(library.borrow_book(input("Membership ID: "), input("ISBN: ")))

        elif choice == "4":
            print(library.return_book(input("Membership ID: "), input("ISBN: ")))

        elif choice == "5":
            print(library.search_books(input("Keyword: ")))

        elif choice == "6":
            print(library.display_all_books())

        elif choice == "7":
            mem_id = input("Membership ID: ")
            borrower = library.find_borrower(mem_id)
            if borrower:
                print(borrower.list_borrowed())
            else:
                print("Borrower not found.")

        elif choice == "8":
            print(library.check_overdue(input("Membership ID: ")))

        elif choice == "9":
            print("👋 Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()

from datetime import datetime, timedelta
from typing import Optional, List
from .book import Book
from .borrower import Borrower

class Library:
    def __init__(self):
        self.books: List[Book] = []
        self.borrowers: List[Borrower] = []

    # --- Book Management ---
    def add_book(self, book: Book):
        existing = self.find_book(book.isbn)
        if existing:
            existing.quantity += book.quantity
        else:
            self.books.append(book)

    def find_book(self, isbn: str) -> Optional[Book]:
        for b in self.books:
            if b.isbn == isbn:
                return b
        return None

    def display_all_books(self) -> str:
        if not self.books:
            return "No books in library."
        return "\n".join(str(b) for b in self.books)

    # --- Borrower Management ---
    def add_borrower(self, borrower: Borrower) -> bool:
        if self.find_borrower(borrower.membership_id):
            return False
        self.borrowers.append(borrower)
        return True

    def find_borrower(self, membership_id: str) -> Optional[Borrower]:
        for br in self.borrowers:
            if br.membership_id == membership_id:
                return br
        return None

    # --- Borrow / Return ---
    def borrow_book(self, membership_id: str, isbn: str) -> str:
        borrower = self.find_borrower(membership_id)
        if not borrower:
            return "Borrower not found."

        book = self.find_book(isbn)
        if not book:
            return "Book not found."

        if not book.is_available():
            return "Book unavailable."

        due_date = datetime.now() + timedelta(days=14)
        borrower.borrow(isbn, book.title, due_date.isoformat())
        book.quantity -= 1
        return f"✅ {book.title} borrowed. Due: {due_date.date()}"

    def return_book(self, membership_id: str, isbn: str) -> str:
        borrower = self.find_borrower(membership_id)
        if not borrower:
            return "Borrower not found."
        if borrower.return_book(isbn):
            book = self.find_book(isbn)
            if book:
                book.quantity += 1
            return "✅ Book returned."
        return "❌ Borrow record not found."

    # --- Search ---
    def search_books(self, keyword: str) -> str:
        keyword = keyword.lower()
        results = [
            str(b)
            for b in self.books
            if keyword in b.title.lower()
            or keyword in b.author.lower()
            or keyword in b.genre.lower()
            or keyword in b.isbn.lower()
        ]
        return "\n".join(results) if results else "No matching books."

    # --- Overdue check ---
    def check_overdue(self, membership_id: str) -> str:
        borrower = self.find_borrower(membership_id)
        if not borrower:
            return "Borrower not found."
        now = datetime.now()
        overdue = []
        for isbn, title, due_iso in borrower.borrowed_books:
            try:
                due = datetime.fromisoformat(due_iso)
                if now > due:
                    overdue.append(f"{title} (ISBN: {isbn}) was due on {due.date()}")
            except Exception:
                continue
        return "\n".join(overdue) if overdue else "No overdue books."

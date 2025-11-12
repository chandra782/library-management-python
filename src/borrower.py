from datetime import datetime
from typing import List, Tuple
# tuple structure: (book_isbn, book_title, due_date_iso)

class Borrower:
    def __init__(self, name: str, contact: str, membership_id: str):
        self.name = name
        self.contact = contact
        self.membership_id = membership_id
        self.borrowed_books: List[Tuple[str, str, str]] = []  # (isbn, title, due_date_iso)

    def update_contact(self, new_contact: str):
        self.contact = new_contact

    def borrow(self, isbn: str, title: str, due_date_iso: str):
        self.borrowed_books.append((isbn, title, due_date_iso))

    def return_book(self, isbn: str) -> bool:
        for rec in self.borrowed_books:
            if rec[0] == isbn:
                self.borrowed_books.remove(rec)
                return True
        return False

    def list_borrowed(self):
        if not self.borrowed_books:
            return "No borrowed books."
        lines = []
        for isbn, title, due in self.borrowed_books:
            try:
                due_date = datetime.fromisoformat(due).date()
            except Exception:
                due_date = due
            lines.append(f"{title} (ISBN: {isbn}) - Due: {due_date}")
        return "\\n".join(lines)

    def __str__(self) -> str:
        return f"{self.name} (ID: {self.membership_id}) | Contact: {self.contact}"

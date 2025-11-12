class Book:
    def __init__(self, title: str, author: str, isbn: str, genre: str, quantity: int):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.genre = genre
        self.quantity = max(0, int(quantity))

    def update_quantity(self, new_quantity: int):
        try:
            new_q = int(new_quantity)
            if new_q >= 0:
                self.quantity = new_q
            else:
                raise ValueError("Quantity cannot be negative.")
        except Exception as e:
            print(f"Error updating quantity: {e}")

    def is_available(self) -> bool:
        return self.quantity > 0

    def to_dict(self) -> dict:
        return {
            "title": self.title,
            "author": self.author,
            "isbn": self.isbn,
            "genre": self.genre,
            "quantity": self.quantity,
        }

    def __str__(self) -> str:
        return f"{self.title} by {self.author} | ISBN: {self.isbn} | {self.genre} | Qty: {self.quantity}"


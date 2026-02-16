
# ===== Library Member =====
class LibraryMember:
    def __init__(self, name):
        self.name = name
        self.borrowed_books = []

    def borrow_book(self, book_title, librarian):
        librarian.lend_book(book_title, self)

    def show_books(self):
        print(f"{self.name} borrowed: {self.borrowed_books}")


# ===== Librarian =====
class Librarian:
    def __init__(self):
        self.available_books = ["Harry Potter", "1984", "The Hobbit"]

    def lend_book(self, book_title, member):
        if book_title in self.available_books:
            self.available_books.remove(book_title)
            member.borrowed_books.append(book_title)
            print(f"{book_title} has been lent to {member.name}")
        else:
            print(f"Sorry, {book_title} is not available")


# ===== Usage =====
librarian = Librarian()
member1 = LibraryMember("Leo")

member1.borrow_book("1984", librarian)
member1.show_books()

member1.borrow_book("1984", librarian)

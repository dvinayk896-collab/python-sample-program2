import json
import os

class Book:
    def __init__(self, title, author, isbn, copies):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.copies = copies

    def to_dict(self):
        return {
            'title': self.title,
            'author': self.author,
            'isbn': self.isbn,
            'copies': self.copies
        }

class Library:
    def __init__(self, db_file='library_db.json'):
        self.db_file = db_file
        self.books = self.load_books()

    def load_books(self):
        if not os.path.exists(self.db_file):
            return []
        with open(self.db_file, 'r') as f:
            return [Book(**book) for book in json.load(f)]

    def save_books(self):
        with open(self.db_file, 'w') as f:
            json.dump([book.to_dict() for book in self.books], f, indent=4)

    def add_book(self, title, author, isbn, copies):
        for book in self.books:
            if book.isbn == isbn:
                book.copies += copies
                self.save_books()
                print(f"Updated copies for '{title}'.")
                return
        new_book = Book(title, author, isbn, copies)
        self.books.append(new_book)
        self.save_books()
        print(f"Added new book '{title}'.")

    def display_books(self):
        if not self.books:
            print("No books available.")
            return
        print("\nAvailable Books:")
        for book in self.books:
            print(f"{book.title} by {book.author} | ISBN: {book.isbn} | Copies: {book.copies}")

    def borrow_book(self, isbn):
        for book in self.books:
            if book.isbn == isbn:
                if book.copies > 0:
                    book.copies -= 1
                    self.save_books()
                    print(f"You have borrowed '{book.title}'.")
                    return
                else:
                    print("Sorry, this book is currently unavailable.")
                    return
        print("Book not found.")

    def return_book(self, isbn):
        for book in self.books:
            if book.isbn == isbn:
                book.copies += 1
                self.save_books()
                print(f"Thank you for returning '{book.title}'.")
                return
        print("Book not found in our system.")

def main():
    library = Library()

    while True:
        print("\n--- Library Menu ---")
        print("1. Add Book")
        print("2. Display Books")
        print("3. Borrow Book")
        print("4. Return Book")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == '1':
            title = input("Enter book title: ")
            author = input("Enter author name: ")
            isbn = input("Enter ISBN: ")
            copies = int(input("Enter number of copies: "))
            library.add_book(title, author, isbn, copies)

        elif choice == '2':
            library.display_books()

        elif choice == '3':
            isbn = input("Enter ISBN of the book to borrow: ")
            library.borrow_book(isbn)

        elif choice == '4':
            isbn = input("Enter ISBN of the book to return: ")
            library.return_book(isbn)

        elif choice == '5':
            print("Exiting Library System. Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
class Library:
    def __init__(self):
        self.books = {}

    def add_book(self, title, author):
        if title in self.books:
            print("Book already exists!")
        else:
            self.books[title] = {
                "author": author,
                "available": True
            }
            print("Book added successfully!")

    def borrow_book(self, title):
        if title not in self.books:
            print("Book does not exist!")
        elif not self.books[title]["available"]:
            print("Book is already borrowed!")
        else:
            self.books[title]["available"] = False
            print("Book borrowed successfully!")

    def return_book(self, title):
        if title not in self.books:
            print("Book does not exist!")
        elif self.books[title]["available"]:
            print("Book is not currently borrowed!")
        else:
            self.books[title]["available"] = True
            print("Book returned successfully!")

    def display_books(self):
        print("\n--- LIBRARY BOOK LIST ---")

        for title, details in self.books.items():
            status = "Available" if details["available"] else "Borrowed"
            print(f"Title: {title}")
            print(f"Author: {details['author']}")
            print(f"Status: {status}")


library = Library()

while True:
    print("\n--- LIBRARY MANAGEMENT SYSTEM ---")
    print("1. Add Book")
    print("2. Borrow Book")
    print("3. Return Book")
    print("4. Display Books")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        title = input("Enter book title: ")
        author = input("Enter author: ")
        library.add_book(title, author)

    elif choice == "2":
        title = input("Enter book title: ")
        library.borrow_book(title)

    elif choice == "3":
        title = input("Enter book title: ")
        library.return_book(title)

    elif choice == "4":
        library.display_books()

    elif choice == "5":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")
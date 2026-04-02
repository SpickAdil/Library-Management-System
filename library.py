class Library:
    def __init__(self):
        
        self.books = ["Python", "Java", "C++", "Data Science"]

    def add_book(self, book):
        if book.title() in self.books:
            print("Book already exists!")
        else:
            self.books.append(book.title())
            print(f'"{book}" added successfully.')

    def show_books(self):
        if not self.books:
            print("No books available.")
        else:
            print("\nAvailable Books:")
            for i, book in enumerate(self.books, 1):
                print(f"{i}. {book}")

    def issue_book(self, book):
        if book.title() in self.books:
            self.books.remove(book.title())
            print(f'"{book}" issued successfully.')
        else:
            print("Book not available.")

    def return_book(self, book):
        self.books.append(book.title())
        print(f'"{book}" returned successfully.')

    def search_book(self, book):
        if book.title() in self.books:
            print(f'"{book}" is available.')
        else:
            print(f'"{book}" is not in library.')

lib = Library()

while True:
    print("\n===== Library Menu =====")
    print("1. Add Book")
    print("2. Show Books")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Search Book")
    print("6. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            book = input("Enter book name: ")
            lib.add_book(book)

        elif choice == 2:
            lib.show_books()

        elif choice == 3:
            book = input("Enter book name to issue: ")
            lib.issue_book(book)

        elif choice == 4:
            book = input("Enter book name to return: ")
            lib.return_book(book)

        elif choice == 5:
            book = input("Enter book name to search: ")
            lib.search_book(book)

        elif choice == 6:
            print("Thank you! Exiting Library...")
            break

        else:
            print("Invalid choice. Try again.")

    except ValueError:
        print("Please enter a number only.")

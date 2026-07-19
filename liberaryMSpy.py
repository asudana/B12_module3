
# Library Management System using Python OOP

# Menu
def menu():
    print("\n=========================================")
    print("       LIBRARY MANAGEMENT SYSTEM")
    print("=========================================")
    print("1. Add Book")
    print("2. Register Member")
    print("3. Borrow Book")
    print("4. Return Book")
    print("5. Show All Books")
    print("6. Show All Members")
    print("7. Search Book")
    print("8. Exit")

#  Class:Person
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_info(self):
        print(f"Name : {self.name}")
        print(f"Age : {self.age}")


# Class:Member
class Member(Person):
    def __init__(self, member_id, name, age):
        super().__init__(name, age)
        self.member_id = member_id
        self.borrowed_books = []

    def borrow_book(self, book):
        if book in self.borrowed_books:
            print("Already borrowed this book.")
            return False

        self.borrowed_books.append(book)
        return True

    def return_book(self, book):
        if book in self.borrowed_books:
            self.borrowed_books.remove(book)
            return True
        return False

    def display_info(self):
        print(f"Member ID : {self.member_id}")
        print(f"Name : {self.name}")
        print(f"Age  : {self.age}")
        print(f"Borrowed Books : {len(self.borrowed_books)}")


# Class:Book
class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.__available = True

    @property
    def available(self):
        return self.__available

    @available.setter
    def available(self, value):
        self.__available = value

    def display_book(self):
        status = "Available" if self.available else "Borrowed"
        print(f"ISBN : {self.isbn}")
        print(f"Title : {self.title}")
        print(f"Author : {self.author}")
        print(f"Status : {status}")


# Class:Library
class Library:
    def __init__(self):
        self.books = []
        self.members = []

    def add_book(self, book):
        for b in self.books:
            if b.isbn == book.isbn:
                print("Error: ISBN already exists.")
                return
        self.books.append(book)
        print("Book added successfully!")


    def register_member(self, member):
        for m in self.members:
            if m.member_id == member.member_id:
                print("Error: ID already exists.")
                return
        self.members.append(member)
        print("Member registered successfully!")


    def borrow_book(self, member_id, isbn):
        member = self.find_member(member_id)
        if member is None:
            print("Member not found.")
            return
        book = self.find_book(isbn)
        if book is None:
            print("Book not found.")
            return
        if not book.available:
            print("Sorry!This book is currently unavailable.")
            return
        if book in member.borrowed_books:
            print("Member cannot borrow the same book twice.")
            return
        member.borrow_book(book)
        book.available = False
        print("Book borrowed successfully.")



    def return_book(self, member_id, isbn):
        member = self.find_member(member_id)
        if member is None:
            print("Member not found.")
            return
        book = self.find_book(isbn)
        if book is None:
            print("Book not fund.")
            return
        if member.return_book(book):
            book.available = True
            print("Book returned successfully.")
        else:
            print("This member didn't borrow this book.")


    def show_books(self):
        if len(self.books) == 0:
            print("No books available. ")
            return
        print("\n---- BOOK LIST ----")
        for book in self.books:
            book.display_book()
            print("------------")


    def show_members(self):
        if len(self.members) == 0:
            print("No members registered.")
            return
        print("\n---- MEMBER LIST ----")
        for member in self.members:
            member.display_info()
            print("--------------")


    def search_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                print("\nBook Found!")
                print()
                book.display_book()
                return
        print("Book not found.")



# Run Main
library = Library()

while True:
    menu()
    try:
        choice = int(input("Enter your choice: "))
        if choice == 1:
            print("\n----- Add New Book -----")
            title = input("Enter Book Title : ").strip()
            if title == "":
                raise ValueError("Book title cannot be empty")
            author = input("Enter Author : ").strip()
            if author == "":
                raise ValueError("Author name cannot be empty")
            isbn = input("Enter ISBN : ").strip()
            if isbn == "":
                raise ValueError("ISBN cannot be empty")
            library.add_book(Book(title, author, isbn))

        elif choice == 2:
            print("\n-- Register Member --")
            member_id = input("Enter Member ID : ").strip()
            if member_id == "":
                raise ValueError("Member ID cannot be empty")
            name = input("Enter Name : ").strip()
            if name == "":
                raise ValueError("Name cannot be empty")
            try:
                age = int(input("Enter Age : "))
            except ValueError:
                print("Invalid age input.")
                input("\nPress Enter to continue.")
                continue

            if age <= 0:
                raise ValueError("Age must be greater than 0")
            library.register_member(Member(member_id, name, age))

        elif choice == 3:
            print("\n--- Borrow Book ---")
            member = input("Enter Member ID : ")
            isbn = input("Enter Book ISBN : ")
            library.borrow_book(member, isbn)

        elif choice == 4:
            print("\n--- Return Book ---")

            member = input("Enter Member ID : ")
            isbn = input("Enter Book ISBN : ")
            library.return_book(member, isbn)

        elif choice == 5:
            library.show_books()

        elif choice == 6:
            library.show_members()

        elif choice == 7:
            print("\n--- Search Book ---")

            title = input("Enter Book Title : ").strip()
            if title == "":
                raise ValueError("Book title cannot be empty")
            library.search_book(title)

        elif choice == 8:
            print("\nThank you for using Library Management System.")
            print("Goodbye!")
            break

        else:
            print("Invalid menu, please choice correct menu")

    except ValueError as err:
        print("Error:", err)

    except Exception as err:
        print("Unexpected Error:", err)

    input("\nPress Enter to continue...")

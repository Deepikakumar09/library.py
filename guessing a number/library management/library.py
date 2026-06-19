import random

# Library books
books = [
    "Python Programming",
    "Data Structures",
    "Artificial Intelligence",
    "Machine Learning",
    "Computer Networks"
]

while True:
    print("\n===== Library Management System =====")
    print("1. View Books")
    print("2. Borrow Book")
    print("3. Return Book")
    print("4. Recommend a Random Book")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("\nAvailable Books:")
        for book in books:
            print("-", book)

    elif choice == "2":
        book_name = input("Enter book name to borrow: ")
        if book_name in books:
            books.remove(book_name)
            print(f"{book_name} borrowed successfully!")
        else:
            print("Book not available.")

    elif choice == "3":
        book_name = input("Enter book name to return: ")
        books.append(book_name)
        print(f"{book_name} returned successfully!")

    elif choice == "4":
        if books:
            print("Recommended Book:", random.choice(books))
        else:
            print("No books available for recommendation.")

    elif choice == "5":
        print("Thank you for using the Library Management System!")
        break

    else:
        print("Invalid choice. Please try again.")
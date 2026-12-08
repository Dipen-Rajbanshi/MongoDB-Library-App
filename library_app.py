
from pymongo import MongoClient
from bson.objectid import ObjectId

# Connect to MongoDB
client = MongoClient("mongodb://localhost:27017/")

# Select database and collections
db = client["library"]
books = db["books"]
authors = db["authors"]


# CREATE: Add a new book
def add_book():
    print("\n===== ADD A NEW BOOK =====")

    title = input("Enter book title: ")

    print("\nAvailable authors:")
    view_authors()

    author_id = input("\nEnter the author ID: ")

    try:
        author = authors.find_one({"_id": ObjectId(author_id)})

        if author is None:
            print("Author not found! Please add the author first.")
            return

        year = int(input("Enter publication year: "))
        copies = int(input("Enter number of copies: "))
        ebook_input = input("Is it an ebook? (yes/no): ")

        ebook = ebook_input.lower() == "yes"

        book = {
            "title": title,
            "author": author["_id"],
            "year": year,
            "copies": copies,
            "ebook": ebook
        }

        result = books.insert_one(book)

        print("\nBook added successfully!")
        print("Author:", author["name"])
        print("New book ID:", result.inserted_id)

    except Exception as e:
        print("Invalid author ID or input:", e)


# READ: Display all books
def view_books():
    print("\n===== ALL BOOKS =====")

    for book in books.find():
        author = authors.find_one({"_id": book["author"]})

        if author:
            author_name = author["name"]
        else:
            author_name = "Unknown author"

        print("\nBook ID:", book["_id"])
        print("Title:", book["title"])
        print("Author:", author_name)
        print("Year:", book.get("year", "Not provided"))
        print("Genres:", book.get("genres", "Not provided"))
        print("Copies:", book.get("copies", "Not provided"))
        print("Ebook:", book.get("ebook", "Not provided"))
        print("---------------------------")


# UPDATE: Modify an existing book
def update_book():
    print("\n===== UPDATE A BOOK =====")

    book_id = input("Enter the book ID: ")

    try:
        book = books.find_one({"_id": ObjectId(book_id)})

        if book is None:
            print("Book not found!")
            return

        print("Current title:", book["title"])

        new_title = input("Enter new title: ")
        new_copies = int(input("Enter new number of copies: "))

        result = books.update_one(
            {"_id": ObjectId(book_id)},
            {
                "$set": {
                    "title": new_title,
                    "copies": new_copies
                }
            }
        )

        if result.modified_count > 0:
            print("Book updated successfully!")
        else:
            print("No changes were made.")

    except Exception as e:
        print("Invalid book ID or input:", e)


# DELETE: Remove a book
def delete_book():
    print("\n===== DELETE A BOOK =====")

    book_id = input("Enter the book ID to delete: ")

    try:
        result = books.delete_one(
            {"_id": ObjectId(book_id)}
        )

        if result.deleted_count > 0:
            print("Book deleted successfully!")
        else:
            print("Book not found!")

    except Exception as e:
        print("Invalid book ID:", e)


# CREATE: Add a new author
def add_author():
    print("\n===== ADD A NEW AUTHOR =====")

    name = input("Enter author name: ")

    if authors.find_one({"name": name}):
        print("This author already exists!")
        return

    try:
        birth_year = int(input("Enter birth year: "))
        nationality = input("Enter nationality: ")
        biography = input("Enter short biography: ")

        author = {
            "name": name,
            "birth_year": birth_year,
            "nationality": nationality,
            "biography": biography
        }

        result = authors.insert_one(author)

        print("\nAuthor added successfully!")
        print("New author ID:", result.inserted_id)

    except ValueError:
        print("Birth year must be a number.")


# READ: Display all authors
def view_authors():
    print("\n===== ALL AUTHORS =====")

    for author in authors.find():
        print("\nAuthor ID:", author["_id"])
        print("Name:", author["name"])
        print("Birth year:", author.get("birth_year", "Not provided"))
        print("Nationality:", author.get("nationality", "Not provided"))
        print("Biography:", author.get("biography", "Not provided"))
        print("---------------------------")


# UPDATE: Modify an existing author
def update_author():
    print("\n===== UPDATE AN AUTHOR =====")

    author_id = input("Enter the author ID: ")

    try:
        author = authors.find_one(
            {"_id": ObjectId(author_id)}
        )

        if author is None:
            print("Author not found!")
            return

        print("Current author:", author["name"])
        print("Current birth year:", author.get("birth_year", "Not provided"))

        new_birth_year = int(input("Enter correct birth year: "))

        result = authors.update_one(
            {"_id": ObjectId(author_id)},
            {
                "$set": {
                    "birth_year": new_birth_year
                }
            }
        )

        if result.modified_count > 0:
            print("Author updated successfully!")
        else:
            print("No changes were made.")

    except Exception as e:
        print("Invalid author ID or input:", e)


# DELETE: Remove an author
def delete_author():
    print("\n===== DELETE AN AUTHOR =====")

    author_id = input("Enter the author ID to delete: ")

    try:
        author_object_id = ObjectId(author_id)

        author = authors.find_one({"_id": author_object_id})

        if author is None:
            print("Author not found!")
            return

        # Check whether the author has any books
        book_count = books.count_documents(
            {"author": author_object_id}
        )

        if book_count > 0:
            print("Cannot delete this author!")
            print("This author still has", book_count, "book(s).")
            return

        result = authors.delete_one(
            {"_id": author_object_id}
        )

        if result.deleted_count > 0:
            print("Author deleted successfully!")

    except Exception as e:
        print("Invalid author ID:", e)


# Display application menu
def show_menu():
    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add a book")
    print("2. View all books")
    print("3. Update a book")
    print("4. Delete a book")
    print("5. Add an author")
    print("6. View all authors")
    print("7. Update an author")
    print("8. Delete an author")
    print("9. Exit")


# Main application loop
try:
    while True:
        show_menu()

        choice = input("Enter your choice: ")

        if choice == "1":
            add_book()

        elif choice == "2":
            view_books()

        elif choice == "3":
            update_book()

        elif choice == "4":
            delete_book()

        elif choice == "5":
            add_author()

        elif choice == "6":
            view_authors()

        elif choice == "7":
            update_author()

        elif choice == "8":
            delete_author()

        elif choice == "9":
            print("Thank you for using the Library Management System!")
            break

        else:
            print("Invalid choice! Please select a number from 1 to 9.")

finally:
    client.close()

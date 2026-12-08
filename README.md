# MongoDB Library Management System

## Project Description
This is a simple Library Management System developed using Python and MongoDB. It allows users to manage books and authors through a menu-driven command-line application.

The project demonstrates how Python can connect to MongoDB and perform CRUD (Create, Read, Update, Delete) operations on multiple collections.

## Technologies Used
- Python 3
- MongoDB
- PyMongo
- MongoDB Compass

## Database Structure

**Database:** `library`

The application uses two collections:

### 1. Books Collection (`books`)
Stores information about books:
- `_id`: Unique book ID
- `title`: Book title
- `author`: ObjectId reference to an author in the authors collection
- `year`: Publication year
- `genres`: Book genres
- `copies`: Number of copies
- `ebook`: Whether the book is available as an ebook

### 2. Authors Collection (`authors`)
Stores information about authors:
- `_id`: Unique author ID
- `name`: Author's name
- `birth_year`: Year of birth (optional)
- `nationality`: Nationality (optional)
- `biography`: Short biography (optional)

### Relationship Between Collections
The books and authors collections are connected using MongoDB ObjectId references.

Each book stores the author's ObjectId in its `author` field. The application uses this reference to find and display the author's name.

The application also prevents deleting an author if books are still linked to that author.

## Application Features

### Book Management
- Add a new book
- View all books
- Update book title and number of copies
- Delete a book

### Author Management
- Add a new author
- View all authors
- Update an author's birth year
- Delete an author when no books reference them
- Prevent deletion of authors who still have linked books

## Installation and Usage

### 1. Clone the repository
```bash
git clone https://github.com/Dipen-Rajbanshi/MongoDB-Library-App.git
cd MongoDB-Library-App
```

### 2. Install dependencies
```bash
py -m pip install -r requirements.txt
```

### 3. Start MongoDB
Make sure your local MongoDB server is running.

### 4. Run the application
```bash
py library_app.py
```

## Project Files
- `library_app.py` – Main Python application
- `requirements.txt` – Python dependencies
- `.gitignore` – Files excluded from Git
- `README.md` – Project documentation

## Author
Dipen Rajbanshi

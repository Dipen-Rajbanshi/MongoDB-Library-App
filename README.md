\# Library Management System



\## Project Description



This is a simple Library Management System developed using Python and MongoDB. The application allows users to manage books and authors through a command-line menu.



The project was created as part of the NoSQL course exercise on using MongoDB with Python.



\## Technologies Used



\- Python 3

\- MongoDB

\- PyMongo



\## Database Structure



The application uses a MongoDB database called `library`.



It contains two collections:



\### 1. Books



Each book document contains:

\- title

\- author

\- year

\- copies

\- ebook



\### 2. Authors



Each author document contains:

\- name

\- birth\_year

\- nationality

\- biography



\## Features



The application supports CRUD operations for both collections.



\### Book Management

\- Add a new book

\- View all books

\- Update a book's title and number of copies

\- Delete a book



\### Author Management

\- Add a new author

\- View all authors

\- Update an author's birth year

\- Delete an author



The application uses MongoDB ObjectId to find, update and delete individual documents.



\## Installation and Setup



\### Requirements



\- Python 3

\- MongoDB Server

\- PyMongo



\### Install PyMongo



Run this command:



```bash

py -m pip install -r requirements.txt

```



\### Run the Application



Make sure your MongoDB server is running.



Then run:



```bash

py library\_app.py

```



\## How to Use



When the application starts, a menu appears with nine options.



Choose a number from 1 to 9 to perform an operation:



1\. Add a book

2\. View all books

3\. Update a book

4\. Delete a book

5\. Add an author

6\. View all authors

7\. Update an author

8\. Delete an author

9\. Exit



\## Author



Dipen Rajbanshi


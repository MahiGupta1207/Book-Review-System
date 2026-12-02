# Book Review System

## Project Overview

Book Review System is a web application developed using Python Flask and MongoDB. It allows users to manage books, read book details, and share reviews with ratings.

The project demonstrates NoSQL database concepts, CRUD operations, embedded documents, MongoDB queries, and indexing.

## Technologies Used

- **Python** – Backend programming
- **Flask** – Web framework
- **MongoDB Atlas** – NoSQL database
- **PyMongo** – Python-MongoDB connection
- **HTML** – Frontend structure
- **Jinja2** – Dynamic HTML rendering

## Features

1. Add new books.
2. View book details.
3. Edit existing books.
4. Delete books.
5. Add reviews with ratings.
6. Calculate average book ratings.
7. Search books by title or author.
8. Store reviews as embedded documents in MongoDB.
9. Create a MongoDB index on the title field.
10. Insert sample books using seed data.

## Database Structure

**Database:** `bookreviews`

**Collection:** `books`

Each book document contains:

- `_id`
- `title`
- `author`
- `genre`
- `description`
- `reviews` – An array of embedded review documents.

Each review contains:

- `reviewer`
- `rating`
- `text`

## Project Setup

### 1. Clone the repository

```bash
git clone https://github.com/MahiGupta1207/Book-Review-System
cd Book-Review-System
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure MongoDB

Create a `.env` file in the project root:

```env
MONGO_URI=your_mongodb_connection_string
```

Replace the value with your MongoDB Atlas connection string.

### 6. Insert sample data

```bash
python seed.py
```

### 7. Run the application

```bash
python app.py
```

Open the application at:

`http://127.0.0.1:5000`

## Project Structure

```text
Book Review System/
│
├── app.py
├── db.py
├── seed.py
├── requirements.txt
├── .env
├── .env.example
├── .gitignore
├── README.md
├── answers.md
│
├── templates/
│   ├── index.html
│   ├── add_book.html
│   ├── book_details.html
│   └── edit_book.html
│
├── static/
└── screenshots/
```

## Learning Outcomes

- Understanding MongoDB document-based storage.
- Performing CRUD operations using PyMongo.
- Working with embedded documents and arrays.
- Using MongoDB operators such as `$or`, `$regex`, `$push`, and `$set`.
- Understanding MongoDB indexing.
- Connecting Flask applications with MongoDB Atlas.

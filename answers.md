# NoSQL Assignment – Book Review System

## Q1. Why did you choose MongoDB for this project?

I chose MongoDB because it is a NoSQL document-oriented database that stores data in flexible JSON-like documents. A book and its reviews can be stored together in a single document using embedded documents. This makes it convenient to retrieve book details along with their reviews without requiring complex joins.

## Q2. How are embedded documents used in your project?

In this project, reviews are stored as an array of embedded documents inside each book document. Every review contains the reviewer's name, rating, and review text.

For example:

```json
{
  "title": "Atomic Habits",
  "author": "James Clear",
  "reviews": [
    {
      "reviewer": "Mahi",
      "rating": 5,
      "text": "A very helpful book."
    },
    {
      "reviewer": "Rahul",
      "rating": 4,
      "text": "Simple and practical."
    }
  ]
}
```

This structure keeps related data together and makes retrieving reviews easier.

## Q3. Which MongoDB operations and operators are used in your project?

The project uses the following MongoDB operations:

- `insert_one()` – Adds a new book.
- `find()` – Retrieves multiple books.
- `find_one()` – Retrieves a specific book.
- `update_one()` – Updates book information.
- `$push` – Adds a review to the reviews array.
- `$set` – Updates existing book fields.
- `delete_one()` – Deletes a book.
- `$or` – Searches by title or author.
- `$regex` – Performs partial text matching.
- `create_index()` – Creates an index on the book title.

These operations demonstrate CRUD functionality and important NoSQL database concepts.
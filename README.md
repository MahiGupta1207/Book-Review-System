# Book Review System

A web-based book management and review platform built using **Python Flask and MongoDB Atlas**. Users can explore books, search by title or author, manage book information, and share reviews with ratings.

This project demonstrates practical implementation of NoSQL database concepts, CRUD operations, embedded documents, database indexing, and Flask–MongoDB integration.

## Features

- Add, view, edit, and delete books.
- Search books by title or author.
- Submit reviews with ratings.
- Display average book ratings.
- Store reviews as embedded documents in MongoDB.
- Create and use a MongoDB index on the title field.
- Populate the database with sample books and reviews.
- Responsive and user-friendly interface.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| MongoDB Atlas | Cloud NoSQL database |
| PyMongo | MongoDB integration |
| HTML5 | Frontend structure |
| CSS3 | Styling and responsive layout |
| Jinja2 | Dynamic template rendering |

## Database Design

**Database:** `bookreviews`  
**Collection:** `books`

### Book Document

Each book contains:

- `_id`
- `title`
- `author`
- `genre`
- `description`
- `reviews` – embedded array of review documents

### Review Document

Each embedded review contains:

- `reviewer`
- `rating`
- `text`

Reviews are embedded within their corresponding book document, allowing book information and associated reviews to be stored together.

## Project Setup

### 1. Clone the Repository

```bash
git clone https://github.com/MahiGupta1207/Book-Review-System.git
cd Book-Review-System
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Environment

**Windows:**

```powershell
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure MongoDB Atlas

Create a `.env` file in the project root directory:

```env
MONGO_URI=your_mongodb_atlas_connection_string
```

Replace the placeholder with your MongoDB Atlas connection URI.

**Important:** Never commit your `.env` file or expose your database credentials.

### 6. Populate Sample Data

```bash
python seed.py
```

### 7. Run the Application

```bash
python app.py
```

Open the following URL in your browser:

http://127.0.0.1:5000

## Project Structure

```text
Book-Review-System/
├── app.py
├── db.py
├── seed.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
├── answers.md
├── templates/
│   ├── index.html
│   ├── add_book.html
│   ├── book_details.html
│   └── edit_book.html
├── static/
│   └── style.css
└── screenshots/
```

## Screenshots

Add application screenshots here to demonstrate the interface and functionality.

Recommended screenshots:

- Homepage
- Search results
- Add Book form
- Book details and reviews
- Edit Book form
- MongoDB collection with embedded reviews

## Learning Outcomes

- Understanding document-oriented NoSQL databases.
- Implementing CRUD operations using PyMongo.
- Working with embedded documents and arrays.
- Applying MongoDB query operators such as `$or` and `$regex`.
- Updating documents using `$push` and `$set`.
- Creating and using MongoDB indexes.
- Integrating Flask applications with MongoDB Atlas.
- Developing a responsive web interface using HTML and CSS.

## Author

**Mahi Gupta**

GitHub: [MahiGupta1207](https://github.com/MahiGupta1207)

from flask import Flask, render_template, request, redirect, url_for
from bson.objectid import ObjectId
from db import books_collection

app = Flask(__name__)

@app.route("/")
def home():
    search_query = request.args.get("search", "")

    if search_query:
        books = list(books_collection.find({
            "$or": [
                {"title": {"$regex": search_query, "$options": "i"}},
                {"author": {"$regex": search_query, "$options": "i"}}
            ]
        }))
    else:
        books = list(books_collection.find())

    return render_template("index.html", books=books)
@app.route("/books/new", methods=["GET", "POST"])
def add_book():
    if request.method == "POST":
        book = {
            "title": request.form.get("title"),
            "author": request.form.get("author"),
            "genre": request.form.get("genre"),
            "description": request.form.get("description"),
            "reviews": []
        }

        books_collection.insert_one(book)
        return redirect(url_for("home"))

    return render_template("add_book.html")

@app.route("/books/<book_id>")
def book_details(book_id):
    book = books_collection.find_one({
        "_id": ObjectId(book_id)
    })

    if book is None:
        return "Book not found", 404

    reviews = book.get("reviews", [])

    if reviews:
        average_rating = sum(
            review["rating"] for review in reviews
        ) / len(reviews)
    else:
        average_rating = 0

    return render_template(
        "book_details.html",
        book=book,
        average_rating=round(average_rating, 2)
    )

@app.route("/books/<book_id>/review", methods=["POST"])
def add_review(book_id):
    review = {
        "reviewer": request.form.get("reviewer"),
        "rating": int(request.form.get("rating")),
        "text": request.form.get("text")
    }

    books_collection.update_one(
        {"_id": ObjectId(book_id)},
        {"$push": {"reviews": review}}
    )

    return redirect(url_for("book_details", book_id=book_id))

@app.route("/books/<book_id>/edit", methods=["GET", "POST"])
def edit_book(book_id):
    book = books_collection.find_one({
        "_id": ObjectId(book_id)
    })

    if book is None:
        return "Book not found", 404

    if request.method == "POST":
        updated_book = {
            "title": request.form.get("title"),
            "author": request.form.get("author"),
            "genre": request.form.get("genre"),
            "description": request.form.get("description")
        }

        books_collection.update_one(
            {"_id": ObjectId(book_id)},
            {"$set": updated_book}
        )

        return redirect(url_for("book_details", book_id=book_id))

    return render_template("edit_book.html", book=book)

@app.route("/books/<book_id>/delete", methods=["POST"])
def delete_book(book_id):
    books_collection.delete_one({
        "_id": ObjectId(book_id)
    })

    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)

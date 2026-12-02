
from db import books_collection

books = [
    {
        "title": "Atomic Habits",
        "author": "James Clear",
        "genre": "Self-help",
        "description": "A book about building good habits and breaking bad ones.",
        "reviews": [
            {
                "reviewer": "Mahi",
                "rating": 5,
                "text": "A very helpful book about building good habits."
            },
            {
                "reviewer": "Rahul",
                "rating": 4,
                "text": "Simple and practical ideas."
            }
        ]
    },
    {
        "title": "The Alchemist",
        "author": "Paulo Coelho",
        "genre": "Fiction",
        "description": "A story about following your dreams.",
        "reviews": [
            {
                "reviewer": "Priya",
                "rating": 5,
                "text": "An inspiring and meaningful story."
            },
            {
                "reviewer": "Aman",
                "rating": 4,
                "text": "A beautiful book with a good message."
            }
        ]
    },
    {
        "title": "Rich Dad Poor Dad",
        "author": "Robert Kiyosaki",
        "genre": "Finance",
        "description": "A book about financial education and money management.",
        "reviews": [
            {
                "reviewer": "Neha",
                "rating": 4,
                "text": "Good introduction to financial thinking."
            },
            {
                "reviewer": "Rohit",
                "rating": 5,
                "text": "Changed the way I think about money."
            }
        ]
    },
    {
        "title": "The Psychology of Money",
        "author": "Morgan Housel",
        "genre": "Finance",
        "description": "Explores how people think and behave with money.",
        "reviews": [
            {
                "reviewer": "Karan",
                "rating": 5,
                "text": "Very interesting lessons about money."
            },
            {
                "reviewer": "Anjali",
                "rating": 4,
                "text": "Easy to understand and practical."
            }
        ]
    },
    {
        "title": "Ikigai",
        "author": "Hector Garcia",
        "genre": "Self-help",
        "description": "Explores the Japanese concept of finding purpose in life.",
        "reviews": [
            {
                "reviewer": "Simran",
                "rating": 4,
                "text": "A thoughtful book about finding purpose."
            },
            {
                "reviewer": "Arjun",
                "rating": 5,
                "text": "An enjoyable and motivating read."
            }
        ]
    }
]

for book in books:
    books_collection.update_one(
        {
            "title": book["title"],
            "author": book["author"]
        },
        {"$set": book},
        upsert=True
    )
books_collection.create_index("title")
print("Seed data inserted successfully!")

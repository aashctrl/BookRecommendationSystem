import pandas as pd
# Load datasets
books = pd.read_csv("books.csv")
book_tags = pd.read_csv("book_tags.csv")
tags = pd.read_csv("tags.csv")
# Merge tag names with book tags
merged_tags = book_tags.merge(tags, on="tag_id")
# Merge with books
merged_books = merged_tags.merge(
    books,
    left_on="goodreads_book_id",
    right_on="book_id",
    how="inner"
)
def recommend_by_genre(genre_name, num_books=10):
    # Filter books by genre/tag
    genre_books = merged_books[
        merged_books["tag_name"].str.lower() == genre_name.lower()
    ]
    if genre_books.empty:
        print("\n Genre not found.")
        return
    # Remove duplicate titles
    recommendations = genre_books["title"].drop_duplicates().head(num_books)
    print(f"\n Top {num_books} books in '{genre_name}' genre:\n")
    for i, title in enumerate(recommendations, 1):
        print(f"{i}. {title}")
# User input
genre_input = input("Enter genre: ")
recommend_by_genre(genre_input)
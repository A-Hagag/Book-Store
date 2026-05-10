# ================================
# Online Bookstore System
# Implementation - Browse Book
# ================================

# Book Class
class Book:
    def __init__(self, book_id, title, author, price, stock):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.price = price
        self.stock = stock

    def display_book(self):
        print("\n Book Information")
        print(f"Book ID   : {self.book_id}")
        print(f"Title     : {self.title}")
        print(f"Author    : {self.author}")
        print(f"Price     : ${self.price}")
        print(f"Stock     : {self.stock}")


# ================================
# Main Program
# ================================

# Create sample book
book = Book(
    101,
    "Python Programming",
    "Ahmed Hagag",
    20,
    15
)

# Browse Book
print("=== Online Bookstore System ===")

print("\nBrowsing available book...")

# Display book details
book.display_book()

# Check stock availability
if book.stock > 0:
    print("\nBook is available in stock")
else:
    print("\nBook is out of stock")
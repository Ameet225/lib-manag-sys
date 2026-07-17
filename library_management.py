"""
Library Management System
A menu-driven application using dictionaries for managing books in a library.
Features: Add Book, Issue Book, Return Book, Search Book, Display Books
"""

# Initialize library database
# Format: {book_id: {"title": "", "author": "", "isbn": "", "quantity": 0, "issued": 0}}
library = {}
book_counter = 1000  # Starting ID for books

# ==================== UTILITY FUNCTIONS ====================

def display_menu():
    """Display the main menu options"""
    print("\n" + "=" * 50)
    print("      LIBRARY MANAGEMENT SYSTEM")
    print("=" * 50)
    print("1. Add Book")
    print("2. Issue Book")
    print("3. Return Book")
    print("4. Search Book")
    print("5. Display All Books")
    print("6. Exit")
    print("=" * 50)


def get_valid_input(prompt, input_type=str):
    """
    Get and validate user input
    
    Args:
        prompt (str): Message to display to user
        input_type (type): Expected data type (str, int, float)
    
    Returns:
        Validated input in the specified type
    """
    while True:
        try:
            user_input = input(prompt)
            
            # Handle integer input
            if input_type == int:
                return int(user_input)
            
            # Handle float input
            elif input_type == float:
                return float(user_input)
            
            # Handle string input
            elif input_type == str:
                if not user_input.strip():
                    print("❌ Input cannot be empty. Please try again.")
                    continue
                return user_input.strip()
            
            # Default case
            return user_input
        
        except ValueError:
            print(f"❌ Invalid input. Please enter a valid {input_type.__name__}.")
        except Exception as e:
            print(f"❌ Error: {str(e)}")


# ==================== BOOK MANAGEMENT FUNCTIONS ====================

def add_book():
    """
    Add a new book to the library
    Collects book details and stores in dictionary
    """
    global book_counter
    
    try:
        print("\n--- Add New Book ---")
        
        # Get book details from user
        title = get_valid_input("Enter book title: ", str)
        author = get_valid_input("Enter author name: ", str)
        isbn = get_valid_input("Enter ISBN: ", str)
        quantity = get_valid_input("Enter quantity: ", int)
        
        # Validate quantity
        if quantity < 0:
            print("❌ Quantity cannot be negative!")
            return
        
        # Check if ISBN already exists
        for book_id, book_data in library.items():
            if book_data["isbn"] == isbn:
                print(f"❌ Book with ISBN {isbn} already exists!")
                return
        
        # Create book entry
        book_id = book_counter
        library[book_id] = {
            "title": title,
            "author": author,
            "isbn": isbn,
            "quantity": quantity,
            "issued": 0
        }
        
        book_counter += 1
        print(f"✅ Book added successfully! Book ID: {book_id}")
    
    except Exception as e:
        print(f"❌ Error adding book: {str(e)}")


def issue_book():
    """
    Issue a book to a user
    Decreases available quantity and increases issued count
    Prevents issuing unavailable books
    """
    try:
        if not library:
            print("❌ No books in library!")
            return
        
        print("\n--- Issue Book ---")
        display_all_books()
        
        book_id = get_valid_input("Enter Book ID to issue: ", int)
        
        # Validate book ID
        if book_id not in library:
            print("❌ Invalid Book ID!")
            return
        
        book = library[book_id]
        
        # Check availability
        available_copies = book["quantity"] - book["issued"]
        if available_copies <= 0:
            print(f"❌ '{book['title']}' is currently unavailable!")
            return
        
        quantity_to_issue = get_valid_input("Enter quantity to issue: ", int)
        
        # Validate quantity
        if quantity_to_issue <= 0:
            print("❌ Quantity must be greater than 0!")
            return
        
        if quantity_to_issue > available_copies:
            print(f"❌ Only {available_copies} copies available!")
            return
        
        # Update issued count
        library[book_id]["issued"] += quantity_to_issue
        print(f"✅ Successfully issued {quantity_to_issue} copy(ies) of '{book['title']}'")
    
    except Exception as e:
        print(f"❌ Error issuing book: {str(e)}")


def return_book():
    """
    Return an issued book to the library
    Increases available quantity and decreases issued count
    """
    try:
        if not library:
            print("❌ No books in library!")
            return
        
        print("\n--- Return Book ---")
        display_all_books()
        
        book_id = get_valid_input("Enter Book ID to return: ", int)
        
        # Validate book ID
        if book_id not in library:
            print("❌ Invalid Book ID!")
            return
        
        book = library[book_id]
        
        # Check if book has issued copies
        if book["issued"] == 0:
            print(f"❌ No copies of '{book['title']}' are currently issued!")
            return
        
        quantity_to_return = get_valid_input("Enter quantity to return: ", int)
        
        # Validate quantity
        if quantity_to_return <= 0:
            print("❌ Quantity must be greater than 0!")
            return
        
        if quantity_to_return > book["issued"]:
            print(f"❌ Only {book['issued']} copy(ies) are issued!")
            return
        
        # Update issued count
        library[book_id]["issued"] -= quantity_to_return
        print(f"✅ Successfully returned {quantity_to_return} copy(ies) of '{book['title']}'")
    
    except Exception as e:
        print(f"❌ Error returning book: {str(e)}")


def search_book():
    """
    Search for books in the library
    Allows searching by title, author, or ISBN
    """
    try:
        if not library:
            print("❌ No books in library!")
            return
        
        print("\n--- Search Book ---")
        print("Search by: 1) Title  2) Author  3) ISBN")
        
        choice = get_valid_input("Enter choice (1/2/3): ", int)
        
        if choice not in [1, 2, 3]:
            print("❌ Invalid choice!")
            return
        
        search_term = get_valid_input("Enter search term: ", str).lower()
        found_books = []
        
        # Search through library
        for book_id, book_data in library.items():
            if choice == 1 and search_term in book_data["title"].lower():
                found_books.append((book_id, book_data))
            elif choice == 2 and search_term in book_data["author"].lower():
                found_books.append((book_id, book_data))
            elif choice == 3 and search_term == book_data["isbn"]:
                found_books.append((book_id, book_data))
        
        # Display search results
        if found_books:
            print("\n✅ Search Results:")
            print("-" * 80)
            print(f"{'Book ID':<10} {'Title':<25} {'Author':<15} {'ISBN':<15} {'Available':<10}")
            print("-" * 80)
            
            for book_id, book_data in found_books:
                available = book_data["quantity"] - book_data["issued"]
                print(f"{book_id:<10} {book_data['title']:<25} {book_data['author']:<15} "
                      f"{book_data['isbn']:<15} {available:<10}")
        else:
            print("❌ No books found matching your search!")
    
    except Exception as e:
        print(f"❌ Error searching book: {str(e)}")


def display_all_books():
    """
    Display all books in the library with their details
    Shows availability status for each book
    """
    try:
        if not library:
            print("❌ Library is empty!")
            return
        
        print("\n--- All Books in Library ---")
        print("-" * 100)
        print(f"{'Book ID':<10} {'Title':<25} {'Author':<15} {'ISBN':<15} {'Total':<8} {'Issued':<8} {'Available':<10}")
        print("-" * 100)
        
        for book_id, book_data in library.items():
            available = book_data["quantity"] - book_data["issued"]
            status = "✅ In Stock" if available > 0 else "❌ Out of Stock"
            print(f"{book_id:<10} {book_data['title']:<25} {book_data['author']:<15} "
                  f"{book_data['isbn']:<15} {book_data['quantity']:<8} {book_data['issued']:<8} {available:<10} {status}")
    
    except Exception as e:
        print(f"❌ Error displaying books: {str(e)}")


# ==================== MAIN PROGRAM ====================

def main():
    """
    Main function to run the Library Management System
    Provides menu-driven interface for all operations
    """
    print("\n" + "🎉" * 25)
    print("  Welcome to Library Management System!")
    print("🎉" * 25)
    
    while True:
        try:
            display_menu()
            choice = get_valid_input("Enter your choice (1-6): ", int)
            
            if choice == 1:
                add_book()
            
            elif choice == 2:
                issue_book()
            
            elif choice == 3:
                return_book()
            
            elif choice == 4:
                search_book()
            
            elif choice == 5:
                display_all_books()
            
            elif choice == 6:
                print("\n" + "=" * 50)
                print("Thank you for using Library Management System!")
                print("Goodbye! 👋")
                print("=" * 50 + "\n")
                break
            
            else:
                print("❌ Invalid choice! Please enter a number between 1 and 6.")
        
        except KeyboardInterrupt:
            print("\n\n⚠️ Program interrupted by user.")
            print("=" * 50)
            break
        
        except Exception as e:
            print(f"❌ Unexpected error: {str(e)}")


# ==================== ENTRY POINT ====================

if __name__ == "__main__":
    main()

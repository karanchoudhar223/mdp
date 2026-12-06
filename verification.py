
from book_verification.database import BOOKS, SHELVES


def verify_book(book_barcode, shelf_barcode):

    book_barcode = str(book_barcode).strip()
    shelf_barcode = str(shelf_barcode).strip()

    # Check whether book exists
    if book_barcode not in BOOKS:
        return {
            "status": "UNKNOWN_BOOK",
            "message": "Book not found in database"
        }

    # Check whether shelf exists
    if shelf_barcode not in SHELVES:
        return {
            "status": "UNKNOWN_SHELF",
            "message": "Shelf not found in database"
        }

    # Get book and shelf information
    book_title = BOOKS[book_barcode][0]
    correct_shelf = BOOKS[book_barcode][1]
    current_shelf = SHELVES[shelf_barcode]

    # Compare shelf locations
    if current_shelf == correct_shelf:
        return {
            "status": "CORRECT",
            "title": book_title,
            "current_shelf": current_shelf,
            "correct_shelf": correct_shelf,
            "message": "Book is correctly placed"
        }

    else:
        return {
            "status": "MISPLACED",
            "title": book_title,
            "current_shelf": current_shelf,
            "correct_shelf": correct_shelf,
            "message": "Book is on the wrong shelf"
        }

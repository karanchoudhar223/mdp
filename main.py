
from barcode_scanner.scanner import scan_barcodes
from book_verification.verification import verify_book


def main():

    print("\n================================")
    print("     LIBRARY ROBOT SYSTEM")
    print("================================")

    try:
        # Step 1: Scan book and shelf barcodes
        book_barcode, shelf_barcode = scan_barcodes()

        # Step 2: Handle scanning cancellation
        if book_barcode is None or shelf_barcode is None:
            print("\nScanning cancelled.")
            return

        # Step 3: Verify book placement
        result = verify_book(book_barcode, shelf_barcode)

        # Step 4: Display verification result
        print("\n================================")
        print("       VERIFICATION RESULT")
        print("================================")

        print("Status:", result["status"])
        print("Message:", result["message"])

        if "title" in result:
            print("Book title:", result["title"])
            print("Current shelf:", result["current_shelf"])
            print("Correct shelf:", result["correct_shelf"])

        # Step 5: Display final message
        if result["status"] == "MISPLACED":
            print("\nWARNING: BOOK IS ON THE WRONG SHELF!")
            print("Please move the book to:", result["correct_shelf"])

        elif result["status"] == "CORRECT":
            print("\nSUCCESS: BOOK IS CORRECTLY PLACED!")

        print("================================")

    except RuntimeError as error:
        print("\nERROR:", error)


if __name__ == "__main__":
    main()

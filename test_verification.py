
from .verification import verify_book


# TEST 1: Book on correct shelf
print("\nTEST 1: Correct Placement")
result = verify_book("1001", "501")
print(result)


# TEST 2: Book on wrong shelf
print("\nTEST 2: Misplaced Book")
result = verify_book("1002", "503")
print(result)


# TEST 3: Book barcode not found
print("\nTEST 3: Unknown Book")
result = verify_book("9999", "501")
print(result)


# TEST 4: Shelf barcode not found
print("\nTEST 4: Unknown Shelf")
result = verify_book("1001", "999")
print(result)

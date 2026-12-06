
import cv2
import zxingcpp


def scan_barcode(prompt):

    camera = cv2.VideoCapture(0)

    if not camera.isOpened():
        raise RuntimeError("Camera could not be opened")

    print("\n" + prompt)
    print("Show the barcode to the camera.")
    print("Press SPACE to accept a detected barcode.")
    print("Press Q to cancel.")

    try:
        while True:

            success, frame = camera.read()

            if not success:
                raise RuntimeError("Unable to capture camera frame")

            # Read barcodes from camera image
            results = zxingcpp.read_barcodes(frame)

            detected_code = None

            if results:
                detected_code = results[0].text

                cv2.putText(
                    frame,
                    "Detected: " + detected_code,
                    (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (0, 255, 0),
                    2
                )

                cv2.putText(
                    frame,
                    "Press SPACE to accept",
                    (20, 80),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (0, 255, 0),
                    2
                )

            else:
                cv2.putText(
                    frame,
                    "Searching for barcode...",
                    (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (0, 0, 255),
                    2
                )

            cv2.imshow("Library Robot Barcode Scanner", frame)

            key = cv2.waitKey(1) & 0xFF

            # Accept detected barcode
            if key == 32 and detected_code:
                return detected_code

            # Cancel scanning
            if key == ord('q'):
                return None

    finally:
        camera.release()
        cv2.destroyAllWindows()


def scan_barcodes():

    # Scan book barcode first
    book_barcode = scan_barcode(
        "STEP 1: Scan the BOOK barcode"
    )
    if book_barcode is None:
        return None, None

    print("Book barcode:", book_barcode)

    # Scan shelf barcode second
    shelf_barcode = scan_barcode(
        "STEP 2: Scan the SHELF barcode"
    )
    if shelf_barcode is None:
        return None, None

    print("Shelf barcode:", shelf_barcode)

    return book_barcode, shelf_barcode

from barcode_scanner.scanner import scan_barcode


print("LIBRARY ROBOT - CAMERA TEST")

barcode = scan_barcode(
    "Show any supported barcode to the camera"
)

if barcode:
    print("\nBarcode successfully scanned!")
    print("Barcode number:", barcode)

else:
    print("\nScanning cancelled.")
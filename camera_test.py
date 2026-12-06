import cv2

print("LIBRARY ROBOT - CAMERA TEST")

camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("ERROR: Camera could not be opened.")

else:
    print("Camera connected successfully!")
    print("Press Q to close the camera.")

    while True:
        success, frame = camera.read()

        if not success:
            print("Unable to capture camera frame.")
            break

        cv2.imshow("Library Robot Camera Test", frame)

        key = cv2.waitKey(1) & 0xFF

        if key == ord('q'):
            break

camera.release()
cv2.destroyAllWindows()

print("Camera test finished.")
import cv2

# Initialize the webcam (0 is usually the default camera)
cap = cv2.VideoCapture(0)

# Check if the webcam is opened correctly
if not cap.isOpened():
    raise IOError("Cannot open webcam")

# Create a window to display the output
cv2.namedWindow('Live Edge Detection', cv2.WINDOW_NORMAL)

# Loop to continuously capture frames from the webcam
while True:
    # Read a frame from the webcam
    # ret is a boolean that is True if the frame was read successfully
    ret, frame = cap.read()

    # If the frame was not read successfully, break the loop
    if not ret:
        print("Failed to grab frame")
        break

    # 1. Convert the frame to grayscale
    # Edge detection works on intensity changes, so color isn't needed.
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # 2. Apply a Gaussian blur to the grayscale image
    # This reduces image noise and helps the edge detector work better.
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)

    # 3. Apply the Canny edge detector
    # This algorithm finds the strong edges in the blurred image.
    # The two numbers (50, 150) are the lower and upper thresholds.
    edges = cv2.Canny(blurred, 50, 150)

    # Display the resulting edge-detected frame
    cv2.imshow('Live Edge Detection', edges)
    
    # Also display the original camera feed for comparison (optional)
    cv2.imshow('Original Webcam', frame)


    # Break the loop if the 'q' key is pressed
    # cv2.waitKey(1) waits for a key press for 1 millisecond
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# When everything is done, release the webcam and destroy all OpenCV windows
print("Closing application...")
cap.release()
cv2.destroyAllWindows()
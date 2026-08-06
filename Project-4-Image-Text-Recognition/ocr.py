import cv2
import pytesseract

# Change this path if Tesseract is installed somewhere else
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Load image
image = cv2.imread("images/sample.jpg")

if image is None:
    print("Error: Image not found. Please place sample.jpg inside the images folder.")
    exit()

# Convert image to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Extract text
text = pytesseract.image_to_string(gray)

print("Recognized Text:")
print(text)

# Save output
with open("output/result.txt", "w", encoding="utf-8") as file:
    file.write(text)

print("\nText saved to output/result.txt")
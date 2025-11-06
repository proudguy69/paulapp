import cv2
import os
import pytesseract

# --- Load image safely ---
filename = "testttt.png"  # change to your file name
path = os.path.abspath(filename)
print("Loading:", path)

img = cv2.imread(path)
if img is None:
    raise FileNotFoundError(f"Cannot read image at {path}")

# --- Preprocess for OCR ---
# Convert to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Denoise while preserving edges
gray = cv2.bilateralFilter(gray, 9, 75, 75)

# Boost contrast
gray = cv2.convertScaleAbs(gray, alpha=1.5, beta=0)

# Adaptive thresholding to separate text cleanly
thresh = cv2.adaptiveThreshold(
    gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 35, 11
)

# Optional inversion if text is light on dark
thresh = cv2.bitwise_not(thresh)

# Save processed image for debugging
cv2.imwrite("processed_debug.png", thresh)
print("Saved processed image -> processed_debug.png")

# --- OCR step ---
config = r'--oem 3 --psm 6 -c tessedit_char_whitelist=ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'
text = pytesseract.image_to_string(thresh, config=config)

# --- Output ---
print("OCR result:")
print(repr(text.strip()))

import cv2
import numpy as np
import datetime

# ---------- FILTER FUNCTIONS ----------
def CARTOONimg(img):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)       # Convert to grayscale
    gray = cv2.medianBlur(gray, 5)                     # Reduce noise
    edges = cv2.adaptiveThreshold(gray, 255,           # Detect edges
                                  cv2.ADAPTIVE_THRESH_MEAN_C,
                                  cv2.THRESH_BINARY, 9, 9)
    color = cv2.bilateralFilter(img, d=9, sigmaColor=300, sigmaSpace=300)  # Smooth colors
    cartoon = cv2.bitwise_and(color, color, mask=edges) # Combine edges & colors
    return cartoon

def PENCILimg(img):
    gray, sketch = cv2.pencilSketch(img, sigma_s=60, sigma_r=0.07, shade_factor=0.05)
    return sketch

def SEPIAimg(img):
    kernel = np.array([[0.272, 0.534, 0.131],
                       [0.349, 0.686, 0.168],
                       [0.393, 0.769, 0.189]])
    sepia = cv2.transform(img, kernel)   # Apply sepia matrix
    sepia = np.clip(sepia, 0, 255)       # Keep values valid
    return sepia

# ---------- STYLE SELECTION ----------
def STYLE(img, style_choice):
    if style_choice == "1":
        return CARTOONimg(img), "cartoon"
    elif style_choice == "2":
        return PENCILimg(img), "sketch"
    elif style_choice == "3":
        return SEPIAimg(img), "sepia"
    else:
        print("Invalid style choice. Defaulting to cartoon.")
        return CARTOONimg(img), "cartoon"

# ---------- PROCESS PHOTO ----------
def PROCESSphoto(path):
    img = cv2.imread(path)                  # Load image
    if img is None:
        print("Error: Could not load image.")
        return
    img = cv2.resize(img, (800, 800))       # Resize to consistent size

    print("\nChoose style:")
    print("1. Cartoon")
    print("2. Pencil Sketch")
    print("3. Sepia")
    style_choice = input("Enter choice (1/2/3): ")

    styled_img, style_name = STYLE(img, style_choice)  # Apply effect

    cv2.imshow("Original", img)             # Show original
    cv2.imshow(style_name.capitalize(), styled_img) # Show processed

    filename = f"{style_name}_output_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
    cv2.imwrite(filename, styled_img)       # Save file
    print(f"✅ Saved as {filename}")

    cv2.waitKey(0)                           # Wait for any key
    cv2.destroyAllWindows()                  # Close all windows

# ---------- MAIN PROGRAM ----------
print("Cartoonify Your Photo")
path = input("Enter image file path: ")
PROCESSphoto(path)
# Cartoonify – Image Cartoon & Sketch Converter using OpenCV

## 📌 Introduction
This Python application converts any photo into artistic styles like Cartoon, Pencil Sketch, and Sepia using OpenCV image processing techniques.

## 🚀 Features
- Cartoon effect using edge detection and bilateral filtering.
- Pencil sketch effect using OpenCV’s built-in pencilSketch function.
- Sepia filter using color transformation matrix.
- Saves output images with unique timestamped filenames.

## 🛠 Technologies Used
- Python 3
- OpenCV
- NumPy
- Datetime module

## 📂 How It Works
1. User provides the path to an image.
2. Program loads and resizes the image.
3. User selects the desired style:
   - **Cartoon**
   - **Pencil Sketch**
   - **Sepia**
4. The effect is applied and shown alongside the original image.
5. Output is saved automatically with a timestamp.

## 📜 Usage
```bash
python cartoonify.py
```
Then enter the path to your image and select the style.

## 📷 Example Outputs
- Cartoon effect retains edges while smoothing colors.
- Pencil Sketch creates a hand-drawn effect.
- Sepia applies a warm vintage look.

## 📈 Future Improvements
- GUI for file selection and style choice.
- Real-time preview via webcam.
- Additional filters and effects.

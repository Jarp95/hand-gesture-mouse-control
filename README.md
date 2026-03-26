# Hand Gesture Mouse Control 🖐️🖱️

A real-time human-computer interaction system that allows controlling the mouse using hand gestures through computer vision.

## 📌 Overview
This project uses a webcam to track hand movements and translate them into mouse actions. It enables cursor control, clicking, and double-clicking based on finger gestures.

## ⚙️ Features
- Cursor movement using index finger tracking
- Left click using finger gesture
- Double click detection
- Smooth cursor motion
- Hand state detection (open/closed)
- Real-time performance with FPS display

## 🧠 Technologies Used
- Python
- OpenCV
- PyAutoGUI
- NumPy

## 🎮 How It Works
- The system detects the hand using computer vision.
- The index finger controls cursor movement.
- Bringing index and middle fingers together triggers a click.
- Fast repeated gesture triggers a double click.

## 📷 Demo
👉 (https://drive.google.com/file/d/1H18WqxLA1rXfycznd7iMmLQqi-Tik8Wr/view?usp=sharing)

## 📁 Project Structure
```
hand-gesture-mouse-control/
│── hand_gesture_mouse.py
│── detectorManos.py
│── README.md
```

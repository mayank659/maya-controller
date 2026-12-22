# Gesture Mouse Control 🖱️🖐️

Control the mouse pointer and click using hand gestures through your laptop camera.

This project uses:

* OpenCV
* MediaPipe
* PyAutoGUI

to track your index fingertip and use hand poses for mouse movement, clicks, and scrolling.

---

# 🚀 Features

✅ Real-time hand tracking using AI
✅ Works directly from laptop webcam
✅ Smooth mouse pointer movement
✅ Left- and right-click gestures
✅ Page scrolling with a two-finger gesture
✅ Triggers one click per held hand pose
✅ No additional hardware required
✅ Beginner-friendly AI + Computer Vision project

---

# 🖱️ Mouse Controls

| Gesture | Action |
| ------- | ------ |
| Closed hand / fist | Left click |
| Open hand / palm | Right click |
| Index + middle fingers raised, other fingers folded | Hold hand high to scroll up; low to scroll down |
| Any other hand pose | Move mouse pointer |

---

# 🛠️ Technologies Used

* Python
* OpenCV
* MediaPipe
* PyAutoGUI

---

# 📦 Installation

## Step 1 - Ensure Python is installed

For Linux and Mac system, please use `python3` instead of `python` in the commands below </br>

Check if python is installed and available in your system PATH on VSCode Terminal (Terminal → New Terminal):
```bash
python -V
```

---
## Step 2 — Download the code

```bash
https://github.com/mayank659/maya-controller/
```

---

## Step 3 — Install Dependencies

```bash
python -m pip install --break-system-packages -r requirements.txt
```

## Step 4 — Download Hand Landmarker Model

```bash
python setup_models.py
```

---

# ▶️ Run the App

```bash
python main.py
```

---

# Close the application

Press Ctrl+C in terminal to close the application

---


# 💻 macOS Permission Setup

For mouse control to work on macOS:

Go to:

System Settings → Privacy & Security

Enable permissions for:

* Accessibility
* Input Monitoring

Allow access for:

* Terminal
  OR
* VS Code
  OR
* PyCharm

Without Accessibility permission, the app may not be able to move or click the mouse.

---

# 🎯 How to Use

1. Run the Python application
2. Keep your hand visible in front of the webcam
3. Use any hand pose other than a fist, open palm, or scroll pose to move the pointer
4. Close your hand into a fist for a left click
5. Open your hand with four fingers raised for a right click
6. Raise index and middle fingers, fold ring and little fingers; hold your hand high to scroll up or low to scroll down
7. Press `q` while the camera preview is active to quit

## Offline use

After Python packages are installed and `models/hand_landmarker.task` is present, hand detection and mouse control run locally; the app does not need an internet connection while running. Internet is only needed to install packages or download the model if they are missing.

---

# 📂 Project Structure

```bash
gesture-control/
│
├── .gitignore
├── main.py
├── README.md
├── requirements.txt
├── setup_models.py
└── models/
    └── hand_landmarker.task
```

---

# 📜 requirements.txt

```txt
mediapipe==0.10.35
opencv-python>=4.8.0
pyautogui>=0.9.54
```

---

# 🧩 How It Works

The application:

1. Captures webcam feed using OpenCV
2. Detects hand landmarks using MediaPipe
3. Identifies finger positions
4. Maps the index fingertip to screen coordinates
5. Recognizes a closed hand as left click and an open hand as right click
6. Uses two raised fingers and hand height to scroll continuously
7. Requires click gestures to remain stable briefly and clicks only once per pose

---

# 🔮 Future Improvements

* Drag-and-drop gestures
* Double-click gesture
* Multi-hand support

---

# 🎓 Learning Outcomes

This project helps students understand:

* Computer Vision
* AI-based gesture recognition
* Human Computer Interaction (HCI)
* Real-time webcam processing
* Automation using Python

---

# 📸 Demo Idea

Use this project during:

* AI Workshops
* Hackathons
* College Tech Fests
* Computer Vision Sessions
* Smart Classroom Demonstrations

---

# ⚠️ Notes

* Ensure good lighting and keep your hand visible to the webcam
* Avoid cluttered backgrounds for better detection
* Keep your palm facing the camera for more reliable open/closed hand detection

---

# Live MediaPipe 
![MediaPipe Hand Tracking Demo](https://google-ai-edge.github.io/mediapipe-samples-web/#/vision/hand_landmarker)
![Google AI Media Pipe] (https://ai.google.dev/edge/mediapipe/solutions/guide)

---

# 👨‍💻 Built With AI + Computer Vision

A futuristic interaction system powered by hand tracking and real-time gesture recognition.

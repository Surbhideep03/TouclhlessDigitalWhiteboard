# 🖐️ Touchless Digital Whiteboard

A computer vision-based interactive whiteboard that allows users to draw, write, and interact on screen using hand gestures — completely touchless. Built using Python, OpenCV, and MediaPipe.

---

## 🚀 Features

- ✋ Real-time hand tracking using webcam
- 🖊️ Draw on screen using index finger
- 🤏 Gesture-based mode switching (draw / select / erase)
- 🧼 Clear canvas functionality
- 🎯 Smooth and responsive drawing experience
- 📷 Works with standard laptop/PC webcam

---

## 🧠 How It Works

The system uses **MediaPipe Hands** to detect hand landmarks and track finger positions. Based on finger gestures:

- Index finger up → Draw mode
- Index + Middle finger up → Selection mode
- Custom gestures → Erase / Reset (if implemented)

The detected hand coordinates are mapped to the screen to simulate a virtual pen.

---

## 🛠️ Tech Stack

- Python 🐍
- OpenCV 👁️
- MediaPipe ✋
- NumPy 🔢

---

## 📦 Installation

Clone the repository:

```bash
git clone https://github.com/your-username/TouchlessDigitalWhiteboard.git
cd TouchlessDigitalWhiteboard

# ✋ Touchless Virtual Button (Hand Gesture Control)

A Python-based **Touchless Control System** that allows you to interact with your computer using **hand gestures**.

This project creates a **virtual button on screen**, and when your finger touches it, it triggers a real keyboard action (like pressing the spacebar).

This is a powerful example of **gesture-based UI and computer vision**.

---

# 🚀 Features

✔ Real-time hand tracking
✔ Touchless virtual button interaction
✔ Detects index finger movement
✔ Triggers keyboard actions automatically
✔ Smooth and interactive experience

---

# 🛠 Technologies Used

* Python
* OpenCV
* MediaPipe (Hand Tracking)
* PyAutoGUI (Keyboard Control)

---

# 📂 Project Structure

```id="v2m8az"
touchless-virtual-button
│
├── main.py
└── README.md
```

👉 Rename your file to **main.py** for cleaner structure.

---

# ⚙️ Installation

1️⃣ Install Python 3.x

2️⃣ Install required libraries:

```bash id="q7d2ml"
pip install opencv-python mediapipe pyautogui
```

---

# ▶️ How to Run

```bash id="j3p9xl"
git clone https://github.com/ravigautam7739/touchless-virtual-button.git
cd touchless-virtual-button
python main.py
```

---

# 🧠 How It Works

1. Webcam captures live video
2. MediaPipe detects hand landmarks
3. Tracks **index finger tip position**
4. A virtual button is drawn on screen
5. When finger enters the button area:

   * Button is considered "pressed"
   * Space key is triggered

---

# 💻 Example Output

```id="b8n4qp"
[Virtual button displayed on screen]

Finger moves into button →

Pressed!
(Space key executed)
```

---

# 🎯 Use Cases

* Touchless control systems
* Gesture-based UI
* Gaming controls
* Smart interfaces
* AI / Computer Vision demos

---

# ⚠️ Notes

* Requires webcam
* Works best in good lighting
* Keep hand clearly visible
* Adjust button position if needed

---

# 🔮 Future Improvements

* Multiple virtual buttons
* Gesture recognition (swipe, pinch)
* Mouse control using hand
* Volume/brightness control
* UI enhancements

---

# ⭐ Support

If you found this project interesting, give it a **star ⭐**.

---

# 📱 Follow for More Projects

I regularly share **Python, AI, and automation projects**.

Stay tuned 🚀


````md
# Gesture Presentation Remote 🖐️🎤

A **hands-free presentation controller** that allows you to control PowerPoint slides using simple hand gestures and a webcam.

This project uses **computer vision** to recognize hand gestures in real time and converts them into keyboard and mouse actions, removing the need for a physical clicker or keyboard.

---

## 📌 Why This Project?

During presentations, speakers often:
- stay near the laptop
- depend on a keyboard or clicker
- lose eye contact with the audience

This project solves that problem by enabling **natural hand-gesture control** of slides, making presentations more interactive and accessible.

---

## 🎥 Demo

![Demo](assets/demo.gif)

*(If the GIF does not load, please check the `assets/demo.gif` file in the repository.)*

---

## 🎮 Gesture Controls

## 🖐️ Gesture Controls

| Gesture      | Description                     | Action                 |
|--------------|---------------------------------|------------------------|
| **Open Palm**| All fingers extended            | Next slide             |
| **Fist**     | All fingers closed              | Previous slide         |
| **Thumbs Up**| Thumb up, other fingers down    | Start / Stop slideshow |
| **OK Sign**  | Thumb touching index finger     | Toggle pointer mode    |

### Pointer Mode
When pointer mode is ON, the mouse cursor follows the **index finger** with smoothing and jitter reduction.

---

## 🧠 How the System Works (Simple Explanation)

1. The webcam captures live video frames.
2. **MediaPipe Hands** detects 21 hand landmarks in real time.
3. Finger positions are analyzed to identify gestures.
4. Each gesture must remain stable for multiple frames.
5. A cooldown mechanism prevents repeated or accidental triggers.
6. Keyboard and mouse actions are sent using **PyAutoGUI**.

---

## 🏗️ Project Architecture

```text
Webcam
  ↓
OpenCV (Video Capture)
  ↓
MediaPipe Hands (Landmarks)
  ↓
Gesture Detection (gestures.py)
  ↓
Stability & State Logic (controller.py)
  ↓
Action Dispatch (PyAutoGUI)
````

---

## 📂 Project Structure

```
gesture-presentation-remote/
├── src/
│   ├── main.py         # Application entry point
│   ├── controller.py   # Gesture state machine & actions
│   ├── gestures.py     # Gesture detection logic
│   ├── pointer.py      # Mouse smoothing & movement
│   ├── config.py       # Configuration values
│   └── utils.py        # Helper functions
├── assets/
│   └── demo.gif        # Demo GIF
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
```

Each file has a **single responsibility**, making the system easier to debug, extend, and explain in interviews.

---

## ⚙️ Configuration

All configurable parameters are stored in:

```
src/config.py
```

You can easily adjust:

* cooldown duration
* gesture sensitivity
* keyboard shortcut keys
* pointer smoothing
* MediaPipe confidence thresholds

---

## 🛠️ Installation

### Prerequisites

* Python 3.8 or above
* A working webcam

### Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Project

From the project root folder:

```bash
python -m src.main
```

---

## ⚠️ Important Usage Notes

* The presentation window **must be focused** (clicked) for key presses to work.
* Good lighting improves gesture recognition accuracy.
* The camera should fully capture the hand.
* Only one hand is supported at a time.

---

## ❌ Known Limitations

* Webcam-based detection can be affected by lighting conditions.
* Requires the presentation window to be in focus.
* Background clutter may cause temporary misdetections.
* Gesture recognition depends on consistent hand posture.

---

## 🔮 Future Improvements

* Automatic focus switching to PowerPoint window
* Calibration phase for different hand sizes
* Support for Google Slides shortcuts
* Multi-monitor support
* Additional accessibility gestures

---

## 🧪 Technologies Used

* **Python**
* **OpenCV**
* **MediaPipe Hands**
* **PyAutoGUI**
* **NumPy**

---

## 💼 Interview Highlights

* Designed a real-time gesture recognition system using computer vision
* Implemented multi-frame stability verification to reduce false positives
* Built a cooldown-based state machine for reliable gesture control
* Modularized the project following clean architecture principles
* Solved real-world issues like jitter, conflicting gestures, and slideshow state handling

---

## 📄 License

This project is licensed under the **MIT License**.
You are free to use, modify, and distribute this project with attribution.

---

## 🙌 Acknowledgements

* MediaPipe by Google for real-time hand landmark detection
* OpenCV for video processing
* PyAutoGUI for OS-level input control

```

---

## ✅ What this README achieves

✔ Clear for beginners  
✔ Professional for recruiters  
✔ Easy to demo  
✔ Explains **why**, not just **how**  
✔ Interview-safe  

---

### 🎯 You are now DONE

Once this README + demo GIF is pushed:
- Your repo is **100% job-ready**
- You can confidently talk about it in interviews
- This is **not a tutorial clone** — it’s an engineered solution

If you want next:
- Interview Q&A
- Resume formatting
- Google Slides support
- `.exe` packaging

Just tell me 👍
```

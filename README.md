# 🖐️ AirDraw AI

**AirDraw AI** lets users draw or write in the air using real-time hand-tracking. It converts hand gestures into digital sketches or text on the screen — no stylus required. Move your hand, make gestures, and watch your artwork appear digitally!

---

## Features

- Draw in the air using your index finger.
- Toggle between **drawing** and **erasing** using the **OK gesture**.
- Clear the canvas at any time with a single click.
- Live camera feed overlayed with your drawing.
- **Customizable brush color** and **brush size** via sidebar.
- Detects hand gestures such as **fist**, **OK sign**, and **two-finger tap**.
- Responsive and interactive canvas for sketches or notes.

---

## Installation

1. Clone the repository:

```bash
git clone https://github.com/yourusername/airdraw-ai.git
cd airdraw-ai
````

2. Create a virtual environment (optional but recommended):

```bash
python -m venv venv
# Linux/macOS
source venv/bin/activate
# Windows
venv\Scripts\activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

> If `requirements.txt` is not available, install manually:

```bash
pip install opencv-python mediapipe numpy streamlit
```

4. Connect a webcam. By default, the app uses `cv2.VideoCapture(1)` for external webcams. Change to `0` for a built-in webcam.

---

## Usage

Run the Streamlit app:

```bash
streamlit run app.py
```

* **Start Drawing:** Check the checkbox to enable drawing.
* **Clear Canvas:** Click the button to erase everything.
* **Brush Settings:** Pick brush color and brush size from the sidebar.
* **Gestures:**

  * **Fist:** Pause drawing temporarily.
  * **OK Sign:** Toggle between **draw** and **erase** mode.
  * **Two-Finger Tap:** Reserved for future interactions.

---

## File Structure

```
airdraw-ai/
│
├─ app.py             # Main Streamlit app
├─ drawing.py         # AirDraw class (canvas, drawing, erase)
├─ handtracking.py    # HandTracker class (gesture detection)
├─ requirements.txt   # Python dependencies
└─ README.md          # This file
```

---

## Hand Gestures

* **Fist:** Stop drawing temporarily.
* **OK Sign:** Switch between drawing and erasing.
* **Two-Finger Tap:** Reserved for future interactions.

---

## Future Improvements

* AI-powered handwriting recognition.
* Save drawings as images.
* Gesture-based brush color and size switching.
* Multi-hand support.

---

## Dependencies

* Python 3.8+
* OpenCV
* Mediapipe
* NumPy
* Streamlit

Install via:

```bash
pip install opencv-python mediapipe numpy streamlit
```

---

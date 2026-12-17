# ✋ Hand Gesture Control Using OpenCV and MediaPipe

## 📌 Project Overview

Hand Gesture Control is a real-time computer vision application developed using **Python, OpenCV, and MediaPipe**. It detects and tracks hand movements through a webcam and uses hand gestures to perform different operations.

The project demonstrates how computer vision can be used to build touchless human-computer interaction systems.

## 🎯 Project Objectives

- Detect and track human hands in real time.
- Identify hand landmarks using MediaPipe.
- Count raised fingers.
- Calculate the distance between the thumb and index finger.
- Control system volume using hand gestures.
- Display real-time FPS.

## 🚀 Features

### 1. Real-Time Hand Detection
- Captures live webcam video.
- Detects hand landmarks.
- Visualizes hand connections and key points.

### 2. Finger Counting
- Identifies raised fingers.
- Counts the number of extended fingers.
- Displays the result on the webcam screen.

### 3. Distance Measurement
- Measures the distance between the thumb tip and index finger tip.
- Displays the distance in pixels.
- Uses the distance as an input for gesture-based control.

### 4. Volume Control
- Controls Windows system volume using thumb-index finger distance.
- Moving the fingers closer reduces volume.
- Moving them farther apart increases volume.

### 5. FPS Monitoring
- Calculates frames per second.
- Displays the real-time processing speed.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| OpenCV | Webcam access and image processing |
| MediaPipe | Hand detection and landmark tracking |
| NumPy | Mathematical calculations |
| PyCAW | Windows system volume control |
| uv | Python environment and dependency management |

## 🧠 How It Works

The application follows this workflow:

1. Capture video through the webcam.
2. Convert the video frame from BGR to RGB.
3. Pass the frame to the MediaPipe hand detection model.
4. Extract 21 hand landmarks.
5. Calculate finger positions and distances.
6. Apply the selected gesture-control operation.
7. Display the processed video with results.

## 📂 Project Structure

```text
Hand_Gesture_Control/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── pyproject.toml
└── .venv/
```

## ⚙️ Installation and Setup

### Step 1: Clone the repository

```bash
git clone https://github.com/your-username/Hand-Gesture-Control.git
cd Hand-Gesture-Control
```

### Step 2: Create a virtual environment

```bash
uv venv --python 3.11
```

### Step 3: Install dependencies

```bash
uv pip install -r requirements.txt
```

### Step 4: Run the application

**Finger Counting**

```bash
uv run app.py --mode count
```

**Distance Measurement**

```bash
uv run app.py --mode distance
```

**Volume Control**

```bash
uv run app.py --mode volume
```

Press `Q` to close the application.

## 📦 Requirements

- Python 3.11
- Webcam
- Windows operating system for volume control
- OpenCV
- MediaPipe
- NumPy
- PyCAW
- comtypes

## 💡 Applications

- Touchless computer interaction
- Gesture-based system control
- Human-computer interaction
- Assistive technology
- Smart automation
- Computer vision applications

## 🔮 Future Enhancements

- Virtual mouse control.
- Gesture-based presentation control.
- Sign language recognition.
- Gesture-based keyboard control.
- Custom gesture recognition.
- Brightness control.
- Integration with smart home systems.

## ⚠️ Limitations

- Requires a working webcam.
- Detection performance depends on lighting and camera quality.
- Volume control is supported only on Windows.
- The current application recognizes basic finger positions rather than a complete vocabulary of hand gestures.

## 👨‍💻 Author

**Santhosh Kumar Puppala**

Computer Science and Engineering – Artificial Intelligence & Machine Learning

## 📜 License

This project is developed for educational and learning purposes. You may use and modify it with appropriate attribution.

---

⭐ If you find this project useful, consider giving the repository a star!

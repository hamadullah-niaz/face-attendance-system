# Face Attendance System using OpenCV

A simple real-time face detection based attendance system built using Python and OpenCV.  
The system detects faces through webcam and automatically logs attendance with date and time in a CSV file.

---
## Features

- Real-time face detection using Haar Cascade
- Webcam-based live processing
- Automatic attendance marking (no manual input needed)
- CSV logging with date and timestamp
- Prevents duplicate attendance in same session
- Lightweight and easy to run on any system

---
## How It Works

1. Webcam captures live video frames
2. Frames are converted to grayscale for faster processing
3. Haar Cascade detects faces in real-time
4. Each detected face is labeled as "User"
5. Attendance is recorded only once per session per face
6. Data is stored in `attendance.csv`

---
## Controls

- Press `q` to quit the application

---
## Output

- Live webcam window with face detection boxes
- Attendance saved in `attendance.csv`

---
## Limitations

- Currently detects faces but does not recognize individual identities
- Uses basic Haar Cascade (not deep learning based)
- Works best in good lighting conditions

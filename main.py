import cv2
import csv
from datetime import datetime

# -----------------------------
# Load Haarcascade
# -----------------------------
face_cascade = cv2.CascadeClassifier(
 r"C:\Users\shubi\Desktop\myeea\open.CV .Le\haarcascade_frontalface_default.xml")

if face_cascade.empty():
    print("Haarcascade load nahi hui")
    exit()

# -----------------------------
# Attendance setup
# -----------------------------
attendance_file = "attendance.csv"
marked_names = set()  # session memory

def mark_attendance(name):
    if name in marked_names:
        return

    now = datetime.now()
    date = now.strftime("%Y-%m-%d")
    time = now.strftime("%H:%M:%S")

    with open(attendance_file, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([name, date, time])

    marked_names.add(name)
    print(f"Attendance marked for {name}")

# -----------------------------
# Camera open
# -----------------------------
cap = cv2.VideoCapture(r"C:\Users\shubi\Desktop\myeea\WhatsApp Video 2026-04-14 at 20.01.29.mp4")
if not cap.isOpened():
    print("Camera open nahi hui")
    exit()

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.resize(frame, (350, 480))
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5
    )

    for (x, y, w, h) in faces:
        name = "User"

        # Mark attendance
        mark_attendance(name)

        # Draw rectangle
        cv2.rectangle(
            frame,
            (x, y),
            (x + w, y + h),
            (0, 255, 0),
            2
        )

        # Draw name
        cv2.putText(
            frame,
            name,
            (x, y - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2
        )

    cv2.imshow("Attendance System", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
import cv2
from ultralytics import YOLO
import imutils
import time

ESP32_URL = "http://192.168.0.NN:81/stream"   # Replace with your ESP32-CAM IP address

model = YOLO("yolov8n.pt")

def connect_camera():
    cap = cv2.VideoCapture(ESP32_URL)
    if not cap.isOpened():
        print("Connecting...")
        time.sleep(1)
        return connect_camera()
    print("Connection to ESP32-CAM established!")
    return cap

cap = connect_camera()

while True:
    ret, frame = cap.read()

    if not ret or frame is None:
        print("Losing Frames... Reconnecting")
        cap.release()
        cap = connect_camera()
        continue

    frame = imutils.resize(frame, width=640)

    results = model(frame, stream=True)

    for r in results:
        for box in r.boxes:
            conf = float(box.conf[0])
            if conf < 0.5:
                continue

            x1, y1, x2, y2 = map(int, box.xyxy[0])
            cls = int(box.cls[0])

            label = model.names[cls]

            cv2.rectangle(frame, (x1, y1), (x2, y2), (0,255,0), 2)
            cv2.putText(
                frame, 
                f"{label} {conf:.2f}", 
                (x1, y1 - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0,255,0),
                2
            )

    cv2.imshow("ESP32 YOLO Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
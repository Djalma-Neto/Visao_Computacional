from ultralytics import YOLO
import cv2

model = YOLO("../utils/yolo-face.pt")
# model = YOLO("../utils/jinx.pt")

camera = cv2.VideoCapture(0)

while True:
    ret, frame = camera.read()
    frame = cv2.flip(frame, 1)

    if not ret:
        break

    results = model(frame)

    for result in results:
        for box in result.boxes:
            x1, y1, x2, y2 = box.xyxy[0]
            x1 = int(x1)
            y1 = int(y1)
            x2 = int(x2)
            y2 = int(y2)
            cv2.rectangle(frame,(x1,y1),(x2,y2),(0,255,0),2)
    cv2.imshow("YOLO Face Detection", frame)
    if cv2.waitKey(1) == 27:
        break
camera.release()
cv2.destroyAllWindows()
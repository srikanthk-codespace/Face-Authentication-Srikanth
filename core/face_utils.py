import cv2
import os

CASCADE_PATH = "haarcascade_frontalface_default.xml"
face_cascade = cv2.CascadeClassifier(CASCADE_PATH)


def capture_face_images(username, progress_callback):
    cam = cv2.VideoCapture(0)
    count = 0

    os.makedirs(f"dataset/{username}", exist_ok=True)

    while count < 20:
        ret, frame = cam.read()
        if not ret:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.3, 5)

        for (x, y, w, h) in faces:
            count += 1
            face = gray[y:y+h, x:x+w]

            cv2.imwrite(f"dataset/{username}/{count}.jpg", face)
            progress_callback(count)

            cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 200, 255), 2)

        cv2.imshow("Face Capture", frame)
        if cv2.waitKey(1) & 0xFF == 27:
            break

    cam.release()
    cv2.destroyAllWindows()

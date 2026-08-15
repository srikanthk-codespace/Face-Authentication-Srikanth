import cv2
import os
import numpy as np
import time

face_cascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
recognizer = cv2.face.LBPHFaceRecognizer.create()


def train_recognizer(username):
    faces = []
    labels = []

    user_path = f"dataset/{username}"

    for img in os.listdir(user_path):
        img_path = os.path.join(user_path, img)
        face = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
        faces.append(face)
        labels.append(0)

    recognizer.train(faces, np.array(labels))


def login_with_face(username):
    train_recognizer(username)

    cam = cv2.VideoCapture(0)
    verified_time = None

    while True:
        ret, frame = cam.read()
        if not ret:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.3, 5)

        for (x, y, w, h) in faces:
            face = gray[y:y+h, x:x+w]
            label, confidence = recognizer.predict(face)

            # 🔐 STRICTER THRESHOLD
            if confidence < 55:   # was 80 earlier
                if verified_time is None:
                    verified_time = time.time()

                cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
                cv2.putText(
                    frame,
                    f"Verified: {username}",
                    (x, y-10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.9,
                    (0, 255, 0),
                    2
                )

                # ⏳ wait 3 seconds
                if time.time() - verified_time >= 3:
                    cam.release()
                    cv2.destroyAllWindows()
                    return True
            else:
                verified_time = None

        cv2.imshow("Login Verification", frame)
        if cv2.waitKey(1) & 0xFF == 27:
            break

    cam.release()
    cv2.destroyAllWindows()
    return False

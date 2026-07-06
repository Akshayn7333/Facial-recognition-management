import cv2
import time
from pathlib import Path

from backend.database import get_user


# =====================================
# PATHS
# =====================================

BASE_DIR = Path(__file__).parent
TRAINER_DIR = BASE_DIR / "trainer"
MODEL_PATH = TRAINER_DIR / "model.yml"


# =====================================
# START RECOGNITION
# =====================================

def start_recognition():

    if not MODEL_PATH.exists():
        print("Model not found!")
        print("Please train the model first.")
        return

    recognizer = cv2.face.LBPHFaceRecognizer_create()
    recognizer.read(str(MODEL_PATH))

    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades +
        "haarcascade_frontalface_default.xml"
    )

    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Could not open camera.")
        return

    prev_time = time.time()

    print("Recognition Started")

    while True:

        ret, frame = cap.read()

        if not ret:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        faces = face_cascade.detectMultiScale(
            gray,
            scaleFactor=1.3,
            minNeighbors=5
        )

        for (x, y, w, h) in faces:

            face = gray[y:y+h, x:x+w]

            user_id, confidence = recognizer.predict(face)

            if confidence < 70:

                name = get_user(user_id)

                label = f"{name} ({100-int(confidence)}%)"

                color = (0,255,0)

            else:

                label = "Unknown"

                color = (0,0,255)

            cv2.rectangle(
                frame,
                (x,y),
                (x+w,y+h),
                color,
                2
            )

            cv2.rectangle(
                frame,
                (x,y-30),
                (x+w,y),
                color,
                -1
            )

            cv2.putText(
                frame,
                label,
                (x+5,y-8),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (255,255,255),
                2
            )

        current_time = time.time()

        fps = 1/(current_time-prev_time)

        prev_time = current_time

        cv2.putText(
            frame,
            f"FPS: {int(fps)}",
            (10,30),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255,255,0),
            2
        )

        cv2.imshow(
            "Face Recognition System",
            frame
        )

        key = cv2.waitKey(1)

        if key == 27:
            break

    cap.release()

    cv2.destroyAllWindows()

    print("Recognition Stopped")


# =====================================
# RUN DIRECTLY
# =====================================

if __name__ == "__main__":
    start_recognition()
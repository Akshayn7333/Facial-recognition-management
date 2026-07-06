import cv2
from pathlib import Path

from backend.database import add_user


# =====================================
# PATHS
# =====================================

BASE_DIR = Path(__file__).parent
DATASET_DIR = BASE_DIR / "dataset"

DATASET_DIR.mkdir(exist_ok=True)


# =====================================
# CAPTURE FUNCTION
# =====================================

def capture_faces(user_id, name):

    print(f"Capturing face for {name} ({user_id})")

    add_user(user_id, name)

    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Could not open camera.")
        return

    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades +
        "haarcascade_frontalface_default.xml"
    )

    count = 0

    while True:

        ret, frame = cap.read()

        if not ret:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        faces = face_cascade.detectMultiScale(
            gray,
            1.3,
            5
        )

        for (x, y, w, h) in faces:

            count += 1

            face = gray[y:y+h, x:x+w]

            filename = DATASET_DIR / f"User.{user_id}.{count}.jpg"

            cv2.imwrite(str(filename), face)

            cv2.rectangle(
                frame,
                (x, y),
                (x+w, y+h),
                (0, 255, 0),
                2
            )

            cv2.putText(
                frame,
                f"{count}/40",
                (x, y-10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 255, 0),
                2
            )

        cv2.imshow("Capturing Faces", frame)

        key = cv2.waitKey(1)

        if key == 27 or count >= 40:
            break

    cap.release()
    cv2.destroyAllWindows()

    print("Capture Complete")


# =====================================
# RUN DIRECTLY
# =====================================

if __name__ == "__main__":

    user_id = int(input("Enter User ID: "))
    name = input("Enter Name: ")

    capture_faces(user_id, name)
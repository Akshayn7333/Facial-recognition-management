import cv2
import numpy as np
from pathlib import Path
from PIL import Image


# =====================================
# PATHS
# =====================================

BASE_DIR = Path(__file__).parent
DATASET_DIR = BASE_DIR / "dataset"
TRAINER_DIR = BASE_DIR / "trainer"

TRAINER_DIR.mkdir(exist_ok=True)


# =====================================
# TRAIN MODEL
# =====================================

def train_model():

    print("Training model...")

    recognizer = cv2.face.LBPHFaceRecognizer_create()

    faces = []
    ids = []

    if not DATASET_DIR.exists():
        print("Dataset folder not found!")
        return False

    for image_file in DATASET_DIR.iterdir():

        if image_file.suffix.lower() != ".jpg":
            continue

        parts = image_file.name.split(".")

        if len(parts) < 3:
            continue

        try:
            user_id = int(parts[1])
        except ValueError:
            continue

        image = Image.open(image_file).convert("L")
        image_np = np.array(image, "uint8")

        faces.append(image_np)
        ids.append(user_id)

    if len(faces) == 0:
        print("No valid training images found!")
        return False

    recognizer.train(faces, np.array(ids))

    model_path = TRAINER_DIR / "model.yml"

    recognizer.save(str(model_path))

    print("Training Complete!")
    print(f"Model saved to: {model_path}")

    return True


# =====================================
# RUN DIRECTLY
# =====================================

if __name__ == "__main__":
    train_model()
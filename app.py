from flask import Flask, render_template, request, jsonify

from backend.capture_face import capture_faces
from backend.train import train_model
from backend.recognize import start_recognition
from backend.database import get_all_users, delete_user

app = Flask(
    __name__,
    template_folder="frontend",
    static_folder="frontend"
)


# =====================================
# HOME PAGE
# =====================================

@app.route("/")
def home():

    return render_template("index.html")


# =====================================
# CAPTURE FACE
# =====================================

@app.route("/capture", methods=["POST"])
def capture():

    data = request.get_json()

    user_id = int(data["id"])
    name = data["name"]

    capture_faces(user_id, name)

    return jsonify({
        "success": True,
        "message": "Face Capture Completed"
    })


# =====================================
# TRAIN MODEL
# =====================================

@app.route("/train", methods=["POST"])
def train():

    success = train_model()

    if success:

        return jsonify({
            "success": True,
            "message": "Training Completed Successfully"
        })

    return jsonify({
        "success": False,
        "message": "Training Failed"
    })


# =====================================
# START RECOGNITION
# =====================================

@app.route("/recognize", methods=["POST"])
def recognize():

    start_recognition()

    return jsonify({
        "success": True,
        "message": "Recognition Closed"
    })


# =====================================
# GET ALL USERS
# =====================================

@app.route("/users")
def users():

    users = get_all_users()

    return jsonify(users)


# =====================================
# DELETE USER
# =====================================

@app.route("/delete/<int:user_id>", methods=["DELETE"])
def remove_user(user_id):

    delete_user(user_id)

    return jsonify({
        "success": True,
        "message": "User Deleted Successfully"
    })


# =====================================
# RUN APPLICATION
# =====================================

if __name__ == "__main__":

    app.run(
        debug=True
    )
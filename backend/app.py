from flask import Flask, request, jsonify
from flask_cors import CORS
import jwt
import datetime

app = Flask(__name__)
CORS(app,origins="*")

SECRET_KEY = "mysecretkey123"

@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()

    if data["username"] == "admin" and data["password"] == "admin":

        token = jwt.encode({
            "user": "admin",
            "exp": datetime.datetime.utcnow() + datetime.timedelta(minutes=30)
        }, SECRET_KEY, algorithm="HS256")

        return jsonify({"token": token})

    return jsonify({"message": "Invalid"}), 401


@app.route("/dashboard")
def dashboard():
    token = request.headers.get("Authorization")

    token = token.split(" ")[1]

    data = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])

    return jsonify({"message": f"Welcome {data['user']}"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
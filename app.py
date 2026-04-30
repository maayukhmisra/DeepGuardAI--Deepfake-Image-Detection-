from flask import Flask, render_template, request, jsonify
import os
from predict import predict_image

app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/")
def home():
    return render_template("index.html")

# NEW API ROUTE (used by JS)
@app.route("/predict", methods=["POST"])
def predict():

    file = request.files["file"]

    path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(path)

    label, confidence = predict_image(path)

    return jsonify({
        "result": label,
        "confidence": round(confidence, 2)
    })

if __name__ == "__main__":
    app.run(debug=True)
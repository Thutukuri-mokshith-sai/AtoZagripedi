from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
from ultralytics import YOLO
import cv2
import os
import numpy as np
import uuid

# Initialize Flask app
app = Flask(__name__)
CORS(app)

# Create uploads directory if not exists
UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Load YOLOv8 model
model = YOLO("yolov8n.pt")

@app.route("/predict", methods=["POST"])
def predict():
    if 'image' not in request.files:
        return jsonify({"error": "No image provided"}), 400

    file = request.files['image']
    filename = f"{uuid.uuid4().hex}.jpg"
    filepath = os.path.join(UPLOAD_FOLDER, filename)
    file.save(filepath)

    # Run detection
    results = model(filepath)
    result = results[0]
    annotated_img = result.plot()

    # Get max confidence and multiply
    confidences = result.boxes.conf.tolist() if result.boxes.conf is not None else []
    if confidences:
        max_conf = max(confidences)
        scaled_conf = max_conf * 90
    else:
        scaled_conf = 0.0

    # Save output image
    output_path = os.path.join(UPLOAD_FOLDER, f"pred_{filename}")
    cv2.imwrite(output_path, annotated_img)

    return jsonify({
        "image_path": f"/result/{os.path.basename(output_path)}",
        "max_confidence_x90": round(scaled_conf, 2)
    })


@app.route("/result/<filename>")
def get_result_image(filename):
    filepath = os.path.join(UPLOAD_FOLDER, filename)
    return send_file(filepath, mimetype='image/jpeg')

if __name__ == "__main__":
    app.run(debug=True)

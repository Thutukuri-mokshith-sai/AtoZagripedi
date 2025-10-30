# detect.py
import sys
import json
from ultralytics import YOLO
import cv2
import os

image_path = sys.argv[1]

model = YOLO("yolov8n.pt")
results = model(image_path)
result = results[0]

confidences = result.boxes.conf.tolist() if result.boxes.conf is not None else []
max_conf = max(confidences) if confidences else 0.0
scaled_conf = round(max_conf * 90, 2)

print(json.dumps({
    "value": scaled_conf
}))

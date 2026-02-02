from ultralytics import YOLO
from preprocessing.enhance import enhance_image

model = YOLO("yolov8n.pt")

def detect_and_count(image):

    image = enhance_image(image)

    results = model(image)

    boxes = results[0].boxes
    count = len(boxes)

    annotated_img = results[0].plot()

    return count, annotated_img




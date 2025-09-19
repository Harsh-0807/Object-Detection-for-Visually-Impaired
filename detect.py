from ultralytics import YOLO

model = YOLO("yolov10m.pt")  # Smallest and fastest

def detect_objects(image):
    results = model(image)[0]
    objects = []
    for box in results.boxes:
        cls = int(box.cls[0])
        name = model.names[cls]
        conf = float(box.conf[0])
        if conf > 0.5:
            objects.append(name)
    return list(set(objects))  # Unique names

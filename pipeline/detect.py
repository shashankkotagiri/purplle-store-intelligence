from ultralytics import YOLO
import cv2
import csv
import requests
from collections import defaultdict

model = YOLO("yolov8n.pt")

video_path = "videos/CAM 2.mp4"

cap = cv2.VideoCapture(video_path)

fps = cap.get(cv2.CAP_PROP_FPS)

visitor_frames = defaultdict(int)
sent_visitors = set()

while True:

    ret, frame = cap.read()

    if not ret:
        break

    results = model.track(
        frame,
        persist=True,
        tracker="bytetrack.yaml",
        classes=[0],
        imgsz=320,
        verbose=False
    )

    if results[0].boxes.id is not None:

        ids = results[0].boxes.id.cpu().numpy().astype(int)

        for track_id in ids:

            visitor_frames[track_id] += 1

            dwell_ms = int(
                (visitor_frames[track_id] / fps) * 1000
            )

            if dwell_ms > 5000 and track_id not in sent_visitors:

                event = [{
                    "event_id": str(track_id),
                    "store_id": "STORE_001",
                    "camera_id": "CAM_2",
                    "visitor_id": f"VIS_{track_id}",
                    "event_type": "ZONE_DWELL",
                    "zone_id": "MAKEUP",
                    "dwell_ms": dwell_ms,
                    "is_staff": False,
                    "confidence": 0.90
                }]

                try:

                    response = requests.post(
                        "http://127.0.0.1:8000/events/ingest",
                        json=event
                    )

                    print(
                        f"Event sent for VIS_{track_id} | Status: {response.status_code}"
                    )

                    sent_visitors.add(track_id)

                except Exception as e:

                    print("API Error:", e)

    annotated_frame = results[0].plot()

    cv2.imshow("Tracking", annotated_frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()

with open("visitor_report.csv", "w", newline="") as f:

    writer = csv.writer(f)

    writer.writerow([
        "visitor_id",
        "dwell_time_seconds"
    ])

    for visitor_id, frames in visitor_frames.items():

        dwell_time = round(
            frames / fps,
            2
        )

        writer.writerow([
            visitor_id,
            dwell_time
        ])

print("\nVisitor Report Generated")
print("Saved as visitor_report.csv")
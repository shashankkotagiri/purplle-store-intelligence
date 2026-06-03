import json
import csv
from datetime import datetime
import random

events = []

with open("visitor_report.csv", "r") as f:
    reader = csv.DictReader(f)

    event_id = 1

    for row in reader:

        zone = random.choice([
    "MAKEUP",
    "SKINCARE",
    "BILLING",
    "FOH"
])

        event = {
            "event_id": str(event_id),
            "store_id": "STORE_001",
            "camera_id": "CAM_2",
            "visitor_id": f"VIS_{row['visitor_id']}",
            "event_type": "ZONE_DWELL",
            "timestamp": datetime.utcnow().isoformat(),
            "zone_id": zone,
            "dwell_ms": int(float(row["dwell_time_seconds"]) * 1000),
            "is_staff": False,
            "confidence": 0.85
        }

        events.append(event)
        event_id += 1

with open("data/events.json", "w") as f:
    json.dump(events, f, indent=4)

print("Events generated")
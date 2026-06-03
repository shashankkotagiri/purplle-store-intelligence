from fastapi import FastAPI
import csv
import json
app = FastAPI()

@app.get("/")
def home():
    return {"message": "Store Intelligence API Running"}

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.get("/metrics")
def metrics():

    import csv
    import json

    total_visitors = 0
    total_dwell = 0

    with open("visitor_report.csv", "r") as f:
        reader = csv.DictReader(f)

        for row in reader:
            total_visitors += 1
            total_dwell += float(row["dwell_time_seconds"])

    avg_dwell = round(total_dwell / total_visitors, 2)

    with open("data/events.json", "r") as f:
        events = json.load(f)

    makeup_visitors = 0
    skincare_visitors = 0

    for event in events:

        if event["zone_id"] == "MAKEUP":
            makeup_visitors += 1

        elif event["zone_id"] == "SKINCARE":
            skincare_visitors += 1

    return {
        "total_visitors": total_visitors,
        "avg_dwell_time": avg_dwell,
        "makeup_visitors": makeup_visitors,
        "skincare_visitors": skincare_visitors
    }
@app.get("/stores/{store_id}/funnel")
def store_funnel(store_id: str):

    import json

    with open("data/events.json", "r") as f:
        events = json.load(f)

    total_visitors = len(events)

    makeup_interest = 0
    high_dwell = 0

    for event in events:

        if event["zone_id"] == "MAKEUP":
            makeup_interest += 1

        if event["dwell_ms"] > 5000:
            high_dwell += 1

    return {
        "store_id": store_id,
        "entry": total_visitors,
        "zone_visit": total_visitors,
        "makeup_interest": makeup_interest,
        "high_dwell": high_dwell
    }
@app.get("/stores/{store_id}/heatmap")
def store_heatmap(store_id: str):

    import json

    with open("data/events.json", "r") as f:
        events = json.load(f)

    zones = {}

    for event in events:

        zone = event["zone_id"]

        if zone not in zones:
            zones[zone] = {
                "zone": zone,
                "visitors": 0,
                "total_dwell_ms": 0
            }

        zones[zone]["visitors"] += 1
        zones[zone]["total_dwell_ms"] += event["dwell_ms"]

    return {
        "store_id": store_id,
        "zones": list(zones.values())
    }
@app.get("/stores/{store_id}/anomalies")
def store_anomalies(store_id: str):

    import json

    with open("data/events.json", "r") as f:
        events = json.load(f)

    anomalies = []

    for event in events:

        if event["dwell_ms"] > 10000:

            anomalies.append({
                "visitor_id": event["visitor_id"],
                "issue": "High Dwell Time",
                "dwell_ms": event["dwell_ms"],
                "zone": event["zone_id"]
            })

    return {
        "store_id": store_id,
        "anomalies": anomalies[:20]
    }
@app.get("/stores/{store_id}/metrics")
def store_metrics(store_id: str):

    import csv
    import json

    total_visitors = 0
    total_dwell = 0

    with open("visitor_report.csv", "r") as f:
        reader = csv.DictReader(f)

        for row in reader:
            total_visitors += 1
            total_dwell += float(row["dwell_time_seconds"])

    avg_dwell = round(total_dwell / total_visitors, 2)

    with open("data/events.json", "r") as f:
        events = json.load(f)

    makeup_visitors = 0
    skincare_visitors = 0

    for event in events:

        if event["zone_id"] == "MAKEUP":
            makeup_visitors += 1

        elif event["zone_id"] == "SKINCARE":
            skincare_visitors += 1

    return {
        "store_id": store_id,
        "total_visitors": total_visitors,
        "avg_dwell_time": avg_dwell,
        "makeup_visitors": makeup_visitors,
        "skincare_visitors": skincare_visitors
    }
@app.get("/events")
def events():

    with open("data/events.json", "r") as f:
        data = json.load(f)

    return data
from fastapi import Body
import json

@app.post("/events/ingest")
def ingest_events(events: list = Body(...)):

    try:
        with open("data/events.json", "r") as f:
            existing_events = json.load(f)

    except:
        existing_events = []

    existing_events.extend(events)

    with open("data/events.json", "w") as f:
        json.dump(existing_events, f, indent=4)

    return {
        "status": "success",
        "events_received": len(events),
        "total_events": len(existing_events)
    }  
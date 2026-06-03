# CHOICES.md

# Engineering Choices

## Choice 1: Detection Model Selection

### Options Considered

* YOLOv8
* YOLOv9
* RT-DETR

### AI Suggestion

AI tools suggested YOLOv8 as the best balance between speed, simplicity, and detection accuracy for retail CCTV footage.

### Final Decision

YOLOv8 was selected.

### Reason

* Easy integration
* Fast inference
* Strong community support
* Suitable for real-time applications

---

## Choice 2: Event Schema Design

### Options Considered

1. Full event schema from challenge specification
2. Simplified event schema

### AI Suggestion

AI tools recommended starting with a simplified schema and extending it later.

### Final Decision

A simplified event schema was implemented.

### Fields Used

* event_id
* store_id
* visitor_id
* event_type
* zone_id
* dwell_ms
* confidence

### Reason

This schema was sufficient to support:

* Visitor analytics
* Heatmaps
* Funnel analytics
* Conversion metrics
* Dashboard visualizations

---

## Choice 3: Tracking Architecture

### Options Considered

* DeepSORT
* StrongSORT
* ByteTrack

### AI Suggestion

ByteTrack was recommended because of its simplicity and strong tracking performance.

### Final Decision

ByteTrack was selected.

### Reason

* Easy setup
* Good ID persistence
* Works well with YOLOv8
* Efficient for CCTV footage

---

## Choice 4: Backend Framework

### Options Considered

* Flask
* FastAPI
* Django

### AI Suggestion

FastAPI was recommended for analytics APIs.

### Final Decision

FastAPI was selected.

### Reason

* Automatic API documentation
* High performance
* Easy REST endpoint creation
* Suitable for production systems

---

## Choice 5: Dashboard Framework

### Options Considered

* Dash
* Streamlit
* React

### AI Suggestion

Streamlit was recommended for rapid prototyping.

### Final Decision

Streamlit was selected.

### Reason

* Minimal code
* Interactive charts
* Fast development
* Easy deployment

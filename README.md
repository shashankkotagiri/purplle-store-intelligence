# Purplle Store Intelligence System

## Overview

This project is an AI-powered Store Intelligence System that processes CCTV footage from retail stores and generates actionable business insights.

The system detects visitors, tracks their movement, computes dwell time, generates behavioral events, exposes analytics APIs, and visualizes store metrics through a live dashboard.

---

## Features

* YOLOv8 Person Detection
* ByteTrack Multi-Object Tracking
* Visitor Counting
* Dwell Time Analytics
* Event Generation Pipeline
* FastAPI Analytics Backend
* Store Heatmap
* Customer Journey Funnel
* AI Anomaly Detection
* Billing Conversion Analytics
* Streamlit Live Dashboard

---

## Project Structure

store-intelligence/

├── pipeline/

│ ├── detect.py

│ ├── events.py

├── app/

│ ├── main.py

├── data/

│ ├── events.json

├── dashboard.py

├── visitor_report.csv

├── README.md

├── DESIGN.md

├── CHOICES.md

---

## Technologies Used

* Python
* YOLOv8
* ByteTrack
* OpenCV
* FastAPI
* Streamlit
* Pandas
* Plotly

---

## Setup

### Create Virtual Environment

python -m venv venv

### Activate Environment

venv\Scripts\activate

### Install Dependencies

pip install ultralytics opencv-python fastapi uvicorn streamlit pandas plotly requests

---

## Running Detection

python pipeline/detect.py

---

## Generate Events

python pipeline/events.py

---

## Start FastAPI

uvicorn app.main:app --reload

---

## Start Dashboard

streamlit run dashboard.py

---

## API Endpoints

GET /

GET /health

GET /metrics

GET /events

GET /stores/{store_id}/metrics

GET /stores/{store_id}/funnel

GET /stores/{store_id}/heatmap

GET /stores/{store_id}/anomalies

POST /events/ingest

---

## Future Improvements

* Re-entry Detection
* Staff Exclusion
* POS Transaction Correlation
* Queue Analytics
* Multi-Store Support
* Real-Time Event Streaming

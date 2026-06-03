# DESIGN.md

# Store Intelligence System – Architecture Design

## System Overview

The Store Intelligence System converts raw CCTV footage into actionable retail analytics.

The system is composed of four major layers:

1. Detection Layer
2. Event Processing Layer
3. Intelligence API Layer
4. Dashboard Layer

---

## Architecture

Raw CCTV Video

↓

YOLOv8 Detection

↓

ByteTrack Tracking

↓

Visitor Sessions

↓

Event Generation

↓

FastAPI Backend

↓

Analytics Engine

↓

Streamlit Dashboard

---

## Detection Layer

The detection layer processes CCTV footage and identifies people present in each frame.

YOLOv8 was used because it provides:

* Fast inference
* High accuracy
* Easy integration
* Good performance on retail CCTV footage

Each detected person receives a bounding box and confidence score.

---

## Tracking Layer

ByteTrack is used for multi-object tracking.

Responsibilities:

* Assign unique IDs
* Maintain identity across frames
* Calculate visitor dwell time
* Reduce duplicate counting

The output is a visitor session represented by a track ID.

---

## Event Generation Layer

Visitor sessions are converted into structured events.

Examples:

* Zone Dwell
* Billing Visit
* Product Interest

Events are stored in JSON format and later consumed by the analytics API.

---

## Intelligence API

FastAPI was selected for backend services.

Reasons:

* High performance
* Simple API development
* Automatic documentation
* Easy deployment

The API exposes:

* Metrics
* Funnel Analytics
* Heatmap Analytics
* Anomaly Detection
* Event Ingestion

---

## Dashboard Layer

A Streamlit dashboard visualizes analytics in real time.

Features include:

* KPI Cards
* Conversion Funnel
* Heatmap
* Visitor Analytics
* Billing Insights
* Anomaly Detection

---

# AI-Assisted Decisions

## Decision 1

AI tools were used to evaluate different tracking approaches.

Suggested options:

* DeepSORT
* StrongSORT
* ByteTrack

ByteTrack was selected because it was simpler to integrate and provided stable tracking performance.

---

## Decision 2

AI tools suggested multiple dashboard frameworks.

Options:

* Dash
* Streamlit
* React

Streamlit was selected because it enabled rapid development and easy visualization.

---

## Decision 3

AI tools suggested different event schemas.

The final schema was simplified to focus on:

* Visitor ID
* Zone
* Dwell Time
* Billing Activity

This schema was sufficient for generating meaningful retail analytics.

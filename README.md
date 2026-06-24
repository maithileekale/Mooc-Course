# 🗑️ Smart Waste Management System for Metropolitan Cities

> *"Building Smarter, Cleaner, and More Sustainable Cities Through Technology."*

---

## 📌 Project Overview

The **Smart Waste Management System** is an IoT-inspired solution built to tackle one of the most pressing urban challenges — inefficient waste collection in metropolitan cities. The system monitors garbage bins in real time by simulating IoT sensor data, tracking fill levels, waste weight, and bin locations, and presenting everything through a professional, interactive Streamlit dashboard.

By replacing fixed collection schedules with data-driven, alert-based decisions, this project demonstrates how smart technology can make cities cleaner, greener, and more cost-efficient.

---

## 👩‍💻 Developer

| Field | Details |
|---|---|
| **Name** | Maithilee Vijay Kale |
| **Roll No** | 20 |
| **PRN No** | 2022011041022 |
| **Degree** | B.Tech – Artificial Intelligence & Machine Learning |
| **Guide** | Mr. Santonshi |
| **University** | D Y Patil Agricultural and Technical University, Talsande, Kolhapur |
| **Academic Year** | 2025-2026 |

---

## 🎯 Objectives

- Monitor garbage bin fill levels across multiple locations in real time
- Track waste weight for collection priority assessment
- Automatically generate alerts when bins reach warning or critical thresholds
- Visualise waste trends and bin statistics through an interactive dashboard
- Display bin locations on a geographic map for field team guidance
- Support smart city waste management goals and urban sustainability

---

## 🚀 Features

### 🔹 Real-Time Garbage Level Monitoring
Continuously tracks fill percentage of each bin and updates the dashboard with the latest sensor readings.

### 🔹 Waste Weight Tracking
Monitors the weight of waste in each bin to assist in determining urgency of collection.

### 🔹 Smart Three-Level Alert System
Automatically classifies each bin into Normal, Warning, or Critical status based on fill level thresholds.

### 🔹 Interactive Streamlit Dashboard
Clean, responsive, SOC-inspired dark-themed interface for comprehensive waste monitoring.

### 🔹 Garbage Trend Visualization
Line and bar charts showing historical fill level and weight trends over time per bin.

### 🔹 Geographic Bin Location Mapping
Interactive Folium-powered map marking the exact location of every monitored bin.

### 🔹 Multiple Bin Monitoring
Tabular view displaying all bins simultaneously, sortable by fill level, weight, or alert status.

---

## 🚨 Alert Level System

| Garbage Level | Status | Action Required |
|---|---|---|
| 0% – 69% | 🟢 Normal | No immediate action needed |
| 70% – 89% | 🟡 Warning | Schedule collection soon |
| 90% – 100% | 🔴 Critical | Immediate collection required |

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.x | Core programming language |
| Streamlit | Interactive dashboard framework |
| Pandas | Sensor data processing and analysis |
| Plotly | Interactive charts, gauges, and graphs |
| Folium | Geographic bin location map rendering |
| NumPy | Numerical data processing |
| CSV | Simulated IoT sensor data storage |
| Git & GitHub | Version control and repository management |

---

## 📂 Project Structure

```
SmartWasteManagement/
│
├── dashboard.py           ← Main Streamlit dashboard application
├── main.py                ← IoT sensor data simulation engine
├── waste_data.csv         ← Simulated sensor dataset
├── requirements.txt       ← Required Python libraries
├── README.md              ← Project documentation
│
├── screenshots/           ← Dashboard screenshots
│   ├── dashboard.png
│   ├── alerts.png
│   ├── trends.png
│   ├── map.png
│   └── bins.png
│
└── .gitignore
```

---

## ⚙️ System Workflow

```
   [ Garbage Bin Sensors ]
   (Simulated IoT Sensors)
             ↓
     [ Data Collection ]
      (waste_data.csv)
             ↓
   [ Python Processing ]
  (Pandas + NumPy Pipeline)
             ↓
[ Dashboard Visualization ]
   (Streamlit + Plotly UI)
             ↓
    [ Alert Generation ]
  (Threshold Classification)
             ↓
[ Waste Collection Decision ]
  (Priority-Based Scheduling)
```

---

## 📊 Dashboard Components

### 1. 🏠 Dashboard Home
- City-wide bin status overview
- Key metrics: total bins, critical count, average fill level

### 2. 📊 Gauge Meter
- Animated real-time fill percentage gauge per bin
- Colour-coded by alert level (green / yellow / red)

### 3. 🔔 Alert Status Panel
- Live alert classification for every bin
- Sorted by urgency for immediate action visibility

### 4. 📈 Waste Trend Analysis
- Historical fill level and weight charts over time
- Line graphs and bar charts for pattern recognition

### 5. 🗺️ Bin Location Map
- Interactive Folium map with bin markers
- Marker colour reflects current alert status

### 6. 📋 Multiple Bin Monitoring Table
- Sortable and filterable table of all bins
- Columns: Bin ID, Fill Level, Weight, Status, Location

---

## 📊 Sample Dataset

| Bin ID | Garbage Level (%) | Weight (kg) | Status | Latitude | Longitude |
|---|---|---|---|---|---|
| BIN-001 | 45 | 8.5 | 🟢 Normal | 16.7050 | 74.2433 |
| BIN-002 | 62 | 11.2 | 🟢 Normal | 16.7062 | 74.2441 |
| BIN-003 | 81 | 16.7 | 🟡 Warning | 16.7078 | 74.2458 |
| BIN-004 | 94 | 19.5 | 🔴 Critical | 16.7091 | 74.2470 |

---

## 🏆 Project Outcomes

- Successfully simulated real-world IoT garbage bin monitoring across multiple locations
- Developed a fully interactive real-time Streamlit dashboard with all core components
- Implemented three-level automated alert classification (Normal, Warning, Critical)
- Integrated Folium-based geographic map for real-time bin location visibility
- Demonstrated practical smart city waste management concepts using IoT principles
- Built a scalable foundation ready for real hardware sensor integration

---

## 🔮 Future Enhancements

- [ ] **Real IoT Sensor Integration** — Physical ultrasonic, weight, and GPS sensors
- [ ] **IBM Cloud Deployment** — Cloud-hosted sensor data pipeline and storage
- [ ] **Node-RED Integration** — Visual flow-based IoT data routing
- [ ] **Mobile Application** — Android and iOS app for field collection teams
- [ ] **AI-Based Waste Prediction** — ML models to forecast bin fill rates in advance
- [ ] **Smart Route Optimization** — AI-planned collection routes to minimize cost and time
- [ ] **Cloud-Based Analytics** — Advanced dashboards with multi-city reporting
- [ ] **Email and SMS Alerts** — Automated notifications to collection staff

---

## 🔒 Application Benefits

- Prevents overflowing bins and related public health issues
- Reduces unnecessary fuel consumption from fixed-schedule collection
- Enables data-driven, priority-based waste collection decisions
- Improves overall city cleanliness and resident satisfaction
- Aligns with national and global smart city sustainability goals

---

## 📜 License

This project is developed for **educational and academic purposes** as part of the B.Tech curriculum at D Y Patil Agricultural and Technical University.

---

## ⭐ Acknowledgements

- [Streamlit](https://streamlit.io/) — Dashboard framework
- [Plotly](https://plotly.com/python/) — Interactive visualization
- [Folium](https://python-visualization.github.io/folium/) — Map rendering
- [Pandas](https://pandas.pydata.org/) — Data processing
- SmartInternz Program — Project inspiration and support
- Open Source IoT and Smart City Research Community

---

*Smart Waste Management System | Maithilee Kale | B.Tech AIML | 2025-2026*
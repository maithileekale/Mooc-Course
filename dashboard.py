import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import random
import os

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Smart Waste Management",
    page_icon="🗑️",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------
# ---------------- CUSTOM CSS ----------------
# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>

/* Main Background */
.stApp {
    background: linear-gradient(to right, #fff1f2, #ffe4e6, #ffffff);
}

/* Main Heading */
h1 {
    color: #0f172a;
    text-align: center;
    font-weight: bold;
}

/* Sub Headings */
h3 {
    color: #1e293b;
}

/* Metric Cards */
[data-testid="metric-container"] {
    background: #ffffff;
    border: 1px solid #fbcfe8;
    padding: 20px;
    border-radius: 15px;
    box-shadow: 0px 3px 10px rgba(0,0,0,0.08);
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: #fdf2f8;
}

/* Buttons */
.stButton>button {
    background-color: #0ea5e9;
    color: white;
    border-radius: 10px;
    border: none;
}

.stButton>button:hover {
    background-color: #0284c7;
}

/* Alert Boxes */
.stAlert {
    border-radius: 12px;
}

/* Tables */
[data-testid="stDataFrame"] {
    background-color: white;
    border-radius: 12px;
}

/* Divider */
hr {
    border: 1px solid #cbd5e1;
}

</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
st.sidebar.title("📋 Project Information")

st.sidebar.info("""
Smart Waste Management System

Developer:
Maithilee Kale

B.Tech AIML
""")

# ---------------- HEADER ----------------
st.markdown("""
<h1>🗑️ Smart Waste Management Dashboard</h1>
<p style='text-align:center;color:gray;'>
Real-Time Waste Monitoring & Smart City Solution
</p>
""", unsafe_allow_html=True)

# ---------------- DESCRIPTION ----------------
st.markdown("""
### Smart City IoT Solution

This system monitors garbage bins using IoT concepts.

Features:
- Real-time Garbage Monitoring
- Smart Alert Generation
- Waste Tracking
- Location Tracking
- Smart City Management
""")

# ---------------- LOAD DATASET ----------------
csv_file = os.path.join(os.path.dirname(__file__), "waste_data.csv")

if os.path.exists(csv_file):
    df = pd.read_csv(csv_file)

    if "garbage_level" in df.columns:
        garbage_level = int(df["garbage_level"].iloc[-1])

        if "weight" in df.columns:
            weight = float(df["weight"].iloc[-1])
        else:
            weight = round(random.uniform(2, 20), 2)

    else:
        garbage_level = random.randint(20, 100)
        weight = round(random.uniform(2, 20), 2)

else:
    garbage_level = random.randint(20, 100)
    weight = round(random.uniform(2, 20), 2)

latitude = 16.7050
longitude = 74.2433

# ---------------- KPI SECTION ----------------

# ---------------- KPI SECTION ----------------

k1, k2, k3, k4 = st.columns(4)

with k1:
    st.metric("🗑️ Total Bins", "3")

with k2:
    st.metric("🚨 Critical Bins", "1")

with k3:
    st.metric("⚡ System Status", "Online")

with k4:
    st.metric("📊 Efficiency", "92%")

st.divider()

# ---------------- METRICS ----------------
m1, m2, m3, m4 = st.columns(4)

with m1:
    st.metric("Garbage Level", f"{garbage_level}%")

with m2:
    st.metric("Weight", f"{weight} kg")

with m3:
    st.metric("Latitude", latitude)

with m4:
    st.metric("Longitude", longitude)

st.divider()

# ---------------- GAUGE CHART ----------------

# ---------------- GAUGE CHART ----------------

fig = go.Figure(go.Indicator(
    mode="gauge+number",
    value=garbage_level,
    title={'text': "Garbage Level (%)"},
    gauge={
        'axis': {'range': [0, 100]},
        'bar': {'color': "green"},
        'steps': [
            {'range': [0, 70], 'color': "lightgreen"},
            {'range': [70, 90], 'color': "yellow"},
            {'range': [90, 100], 'color': "red"}
        ]
    }
))

left, right = st.columns([2, 1])

with left:
    st.plotly_chart(fig, use_container_width=True)

with right:
    st.subheader("🚨 Alert Status")

    if garbage_level >= 90:
        st.error("Critical Alert: Bin Full")

    elif garbage_level >= 70:
        st.warning("Warning: Bin Near Capacity")

    else:
        st.success("Normal Status")



# ---------------- TREND GRAPH ----------------
st.subheader("📈 Garbage Level Trend")

try:

    if os.path.exists(csv_file):

        df = pd.read_csv(csv_file)

        if "garbage_level" in df.columns:

            st.line_chart(df["garbage_level"])

            st.subheader("📄 Historical Waste Data")

            st.dataframe(df, use_container_width=True)

        else:
            st.warning("Column 'garbage_level' not found in dataset")

    else:
        st.warning("waste_data.csv not found")

except Exception as e:
    st.error(f"Dataset Error: {e}")

# ---------------- MAP & DETAILS ----------------

location = pd.DataFrame({
    "lat": [latitude],
    "lon": [longitude]
})

map_col, detail_col = st.columns([2, 1])

with map_col:
    st.subheader("📍 Bin Location")
    st.map(location)

with detail_col:
    st.subheader("📦 Bin Details")
    st.metric("Garbage Level", f"{garbage_level}%")
    st.metric("Weight", f"{weight} kg")
    st.metric("Latitude", latitude)
    st.metric("Longitude", longitude)

# ---------------- BIN TABLE ----------------
bins = pd.DataFrame({
    "Bin ID": ["BIN001", "BIN002", "BIN003"],
    "Garbage Level (%)": [
        random.randint(20, 100),
        random.randint(20, 100),
        random.randint(20, 100)
    ],
    "Weight (kg)": [
        round(random.uniform(2, 20), 2),
        round(random.uniform(2, 20), 2),
        round(random.uniform(2, 20), 2)
    ]
})

st.subheader("🗂️ All Smart Bins")

st.dataframe(
    bins,
    use_container_width=True
)

# ---------------- STATISTICS ----------------
st.subheader("📊 Project Statistics")

s1, s2, s3 = st.columns(3)

with s1:
    st.metric("Total Bins", "3")

with s2:
    st.metric("Critical Bins", "1")

with s3:
    st.metric("Collection Efficiency", "92%")

# ---------------- FOOTER ----------------
st.markdown("---")

st.markdown("""
<center>
<h4>🌍 Smart Waste Management System</h4>
<p>Developed by Maithilee Kale | B.Tech AIML</p>
</center>
""", unsafe_allow_html=True)
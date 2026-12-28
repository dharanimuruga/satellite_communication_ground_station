import streamlit as st
import plotly.graph_objects as go
import numpy as np
import pandas as pd
import paho.mqtt.client as mqtt
import json
import time
import random
import math
from collections import deque

st.set_page_config(
    page_title="Satellite Ground Station Master",
    page_icon="🛰️",
    layout="wide"
)

st.title("🛰️ Satellite Communication & Ground Station")
st.caption("Orbit Tracking | MQTT Telemetry | Link Analysis | Data Logging")

BROKER = "broker.hivemq.com"
PORT = 1883
TOPIC = "satellite/demo/telemetry"

telemetry = deque(maxlen=500)

@st.cache_resource
def connect_mqtt():

    client = mqtt.Client(
        callback_api_version=mqtt.CallbackAPIVersion.VERSION1
    )

    def on_connect(client, userdata, flags, rc):
        if rc == 0:
            client.subscribe(TOPIC)
            print("Ground Station MQTT Connected")

    def on_message(client, userdata, msg):
        try:
            data = json.loads(msg.payload.decode())
            data["Timestamp"] = time.strftime("%H:%M:%S")
            telemetry.append(data)
        except Exception as e:
            print("Telemetry Error:", e)

    client.on_connect = on_connect
    client.on_message = on_message

    client.connect(BROKER, PORT, 60)
    client.loop_start()

    return client

client = connect_mqtt()

st.info("MQTT Ground Station Initializing...")

# Orbit visualization
def orbit_plot(angle):

    radius = 10

    theta = np.linspace(0, 2*np.pi, 200)

    orbit_x = radius * np.cos(theta)
    orbit_y = radius * np.sin(theta)

    sat_x = radius * np.cos(np.radians(angle))
    sat_y = radius * np.sin(np.radians(angle))

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=[0], y=[0],
        mode="markers",
        marker=dict(size=65, color="royalblue"),
        name="Earth"
    ))

    fig.add_trace(go.Scatter(
        x=orbit_x,
        y=orbit_y,
        mode="lines",
        line=dict(color="white", dash="dash"),
        name="Orbit"
    ))

    fig.add_trace(go.Scatter(
        x=[sat_x], y=[sat_y],
        mode="markers",
        marker=dict(size=16, color="yellow"),
        name="Satellite"
    ))

    fig.add_trace(go.Scatter(
        x=[0], y=[3],
        mode="markers",
        marker=dict(size=13, color="red"),
        name="Ground Station"
    ))

    fig.update_layout(
        template="plotly_dark",
        height=450,
        title="Virtual Satellite Orbit",
        xaxis=dict(range=[-12, 12]),
        yaxis=dict(range=[-12, 12], scaleanchor="x")
    )

    return fig

@st.fragment(run_every=2)
def master_dashboard():

    if not telemetry:

        st.warning(
            "Waiting for ESP32 telemetry. "
            "Start Wokwi simulation."
        )

        st.plotly_chart(
            orbit_plot((time.time() * 15) % 360),
            use_container_width=True
        )

        return

    df = pd.DataFrame(list(telemetry))
    latest = df.iloc[-1]

    temperature = float(latest.get("temperature", 0))
    battery = float(latest.get("battery", 0))
    solar = float(latest.get("solar", 0))
    signal = float(latest.get("signal", 0))
    status = str(latest.get("status", "UNKNOWN"))

    angle = (time.time() * 15) % 360

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Temperature", f"{temperature:.1f} °C")
    col2.metric("Battery Voltage", f"{battery:.2f} V")
    col3.metric("Solar Level", f"{solar:.1f}%")
    col4.metric("Signal Strength", f"{signal:.1f}%")

    if status == "NORMAL":
        st.success("Satellite Telemetry Status: NORMAL")
    elif status == "WARNING":
        st.warning("Satellite Telemetry Status: WARNING")
    else:
        st.error(f"Satellite Telemetry Status: {status}")

    st.divider()

    st.subheader("🛰️ Orbit Tracking")

    st.plotly_chart(
        orbit_plot(angle),
        use_container_width=True
    )

    st.metric("Virtual Orbit Angle", f"{angle:.1f}°")

    st.divider()

    st.subheader("📡 Communication Link Analysis")

    distance = math.sqrt(
        (10 * math.cos(math.radians(angle)))**2 +
        (10 * math.sin(math.radians(angle)) - 3)**2
    )

    doppler = 25000 * math.cos(math.radians(angle))

    c1, c2, c3 = st.columns(3)

    c1.metric("Virtual Distance", f"{distance:.2f} units")
    c2.metric("Simplified Doppler", f"{doppler:.0f} Hz")
    c3.metric("ESP32 Signal", f"{signal:.1f}%")

    st.divider()

    st.subheader("📊 Telemetry History")

    if "temperature" in df.columns:
        st.line_chart(
            df.set_index("Timestamp")[["temperature"]]
        )

    if "signal" in df.columns:
        st.line_chart(
            df.set_index("Timestamp")[["signal"]]
        )

    if "solar" in df.columns:
        st.line_chart(
            df.set_index("Timestamp")[["solar"]]
        )

    st.divider()

    st.subheader("📦 Virtual Packet Transmission Statistics")

    total_packets = len(df)

    success_packets = sum(
        1 for _ in range(total_packets)
    )

    c1, c2, c3 = st.columns(3)

    c1.metric("Telemetry Records", total_packets)
    c2.metric("Records Received", success_packets)
    c3.metric("Reception Rate", "100%" if total_packets else "N/A")

    st.caption(
        "These counters represent received MQTT telemetry records, "
        "not actual RF packet transmission measurements."
    )

    st.divider()

    st.subheader("📋 Telemetry Records")

    st.dataframe(
        df,
        use_container_width=True
    )

    csv_data = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "📥 Download Satellite Telemetry CSV",
        csv_data,
        "satellite_master_telemetry.csv",
        "text/csv"
    )

master_dashboard()
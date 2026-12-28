import streamlit as st
import paho.mqtt.client as mqtt
import json
import pandas as pd
import time
from collections import deque

st.set_page_config(
    page_title="Satellite Ground Station",
    page_icon="🛰️",
    layout="wide"
)

st.title("🛰️ Satellite Communication Ground Station")
st.caption("Live ESP32 Telemetry | MQTT | Virtual Satellite Monitoring")

BROKER = "broker.hivemq.com"
PORT = 1883
TOPIC = "satellite/demo/telemetry"

history = deque(maxlen=60)

@st.cache_resource
def start_mqtt():

    client = mqtt.Client(
        callback_api_version=mqtt.CallbackAPIVersion.VERSION1
    )

    def on_connect(client, userdata, flags, rc):
        if rc == 0:
            client.subscribe(TOPIC)

    def on_message(client, userdata, msg):
        try:
            data = json.loads(msg.payload.decode())
            data["time"] = time.strftime("%H:%M:%S")
            history.append(data)
        except Exception as e:
            print("Telemetry error:", e)

    client.on_connect = on_connect
    client.on_message = on_message

    client.connect(BROKER, PORT, 60)
    client.loop_start()

    return client

client = start_mqtt()

st.info("Connecting to Satellite Telemetry MQTT Broker...")

@st.fragment(run_every=2)
def live_dashboard():

    if len(history) == 0:
        st.warning("Waiting for ESP32 telemetry... Start Wokwi simulation.")
        return

    latest = history[-1]

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Temperature",
        f"{latest.get('temperature', 0)} °C"
    )

    col2.metric(
        "Battery Voltage",
        f"{latest.get('battery', 0)} V"
    )

    col3.metric(
        "Solar Level",
        f"{latest.get('solar', 0)} %"
    )

    col4.metric(
        "Signal Strength",
        f"{latest.get('signal', 0)} %"
    )

    status = latest.get("status", "UNKNOWN")

    if status == "NORMAL":
        st.success("Satellite Link Status: NORMAL")
    elif status == "WARNING":
        st.warning("Satellite Link Status: WARNING")
    else:
        st.error(f"Satellite Link Status: {status}")

    df = pd.DataFrame(list(history))

    st.subheader("📊 Live Telemetry Graph")

    if "temperature" in df.columns:
        st.line_chart(
            df.set_index("time")[["temperature"]]
        )

    if "signal" in df.columns:
        st.line_chart(
            df.set_index("time")[["signal"]]
        )

    if "solar" in df.columns:
        st.line_chart(
            df.set_index("time")[["solar"]]
        )

    st.subheader("📡 Latest ESP32 Telemetry")
    st.json(latest)

live_dashboard()
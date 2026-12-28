import streamlit as st
import paho.mqtt.client as mqtt
import pandas as pd
import json
import time
from collections import deque

st.set_page_config(
    page_title="Satellite Data Logger",
    page_icon="🛰️",
    layout="wide"
)

st.title("🛰️ Satellite Telemetry Data Logger")
st.caption("MQTT Live Data | Historical Logging | CSV Export")

BROKER = "broker.hivemq.com"
PORT = 1883
TOPIC = "satellite/demo/telemetry"

data_queue = deque(maxlen=500)

@st.cache_resource
def connect_mqtt():

    client = mqtt.Client(
        callback_api_version=mqtt.CallbackAPIVersion.VERSION1
    )

    def on_connect(client, userdata, flags, rc):
        if rc == 0:
            client.subscribe(TOPIC)

    def on_message(client, userdata, msg):
        try:
            data = json.loads(msg.payload.decode())
            data["Timestamp"] = time.strftime("%Y-%m-%d %H:%M:%S")
            data_queue.append(data)
        except Exception as e:
            print("MQTT Error:", e)

    client.on_connect = on_connect
    client.on_message = on_message

    client.connect(BROKER, PORT, 60)
    client.loop_start()

    return client

client = connect_mqtt()

st.info("MQTT Ground Station Connecting...")

@st.fragment(run_every=2)
def telemetry_logger():

    if not data_queue:
        st.warning("Waiting for ESP32 Telemetry...")
        return

    df = pd.DataFrame(list(data_queue))

    st.success("Satellite Telemetry Receiving")

    st.metric("Total Logged Records", len(df))

    st.subheader("📡 Latest Telemetry")

    latest = df.iloc[-1]

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Temperature",
        str(latest.get("temperature", "N/A")) + " °C"
    )

    col2.metric(
        "Battery",
        str(latest.get("battery", "N/A")) + " V"
    )

    col3.metric(
        "Solar",
        str(latest.get("solar", "N/A")) + " %"
    )

    col4.metric(
        "Signal",
        str(latest.get("signal", "N/A")) + " %"
    )

    st.subheader("📈 Telemetry History")

    if "temperature" in df.columns:
        st.line_chart(
            df.set_index("Timestamp")[["temperature"]]
        )

    if "signal" in df.columns:
        st.line_chart(
            df.set_index("Timestamp")[["signal"]]
        )

    st.subheader("📋 Recorded Data")

    st.dataframe(
        df,
        use_container_width=True
    )

    csv_data = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="📥 Download Telemetry CSV",
        data=csv_data,
        file_name="satellite_telemetry.csv",
        mime="text/csv"
    )

telemetry_logger()
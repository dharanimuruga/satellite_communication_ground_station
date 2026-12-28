import streamlit as st
import random
import time
import pandas as pd
import plotly.graph_objects as go

st.set_page_config(
    page_title="Satellite Packet Simulator",
    page_icon="🛰️",
    layout="wide"
)

st.title("🛰️ Satellite Data Packet Transmission Simulator")

st.caption("Virtual Satellite-to-Ground Communication System")

if "packets" not in st.session_state:
    st.session_state.packets = []

if "sent" not in st.session_state:
    st.session_state.sent = 0

if "received" not in st.session_state:
    st.session_state.received = 0

if "lost" not in st.session_state:
    st.session_state.lost = 0

st.subheader("📡 Communication Control")

packet_size = st.slider(
    "Packet Size (Bytes)",
    64, 1024, 256
)

transmission_rate = st.slider(
    "Transmission Rate (Packets/sec)",
    1, 10, 3
)

loss_probability = st.slider(
    "Simulated Packet Loss (%)",
    0, 30, 5
)

@st.fragment(run_every=1)
def packet_transmission():

    for _ in range(transmission_rate):

        packet_id = st.session_state.sent + 1

        st.session_state.sent += 1

        start_time = time.time()

        success = random.random() > loss_probability / 100

        delay = random.uniform(0.05, 0.5)

        time.sleep(delay / transmission_rate)

        if success:
            st.session_state.received += 1
            status = "RECEIVED"
        else:
            st.session_state.lost += 1
            status = "LOST"

        st.session_state.packets.append({
            "Packet ID": packet_id,
            "Size (Bytes)": packet_size,
            "Delay (ms)": round(delay * 1000, 2),
            "Status": status,
            "Time": time.strftime("%H:%M:%S")
        })

    st.session_state.packets = (
        st.session_state.packets[-100:]
    )

    sent = st.session_state.sent
    received = st.session_state.received
    lost = st.session_state.lost

    success_rate = (
        received / sent * 100 if sent > 0 else 0
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Packets Sent", sent)
    col2.metric("Packets Received", received)
    col3.metric("Packets Lost", lost)
    col4.metric("Success Rate", f"{success_rate:.1f}%")

    if success_rate >= 90:
        st.success("Satellite Communication: STABLE")
    elif success_rate >= 70:
        st.warning("Satellite Communication: DEGRADED")
    else:
        st.error("Satellite Communication: POOR")

    df = pd.DataFrame(st.session_state.packets)

    st.subheader("📊 Packet Transmission Graph")

    if not df.empty:
        graph = df.groupby("Status").size()

        fig = go.Figure(
            data=[
                go.Bar(
                    x=graph.index,
                    y=graph.values
                )
            ]
        )

        fig.update_layout(
            title="Received vs Lost Packets",
            template="plotly_dark"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.subheader("📋 Packet Reception Log")

        st.dataframe(
            df.tail(20),
            use_container_width=True
        )

packet_transmission()
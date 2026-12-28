import streamlit as st
import plotly.graph_objects as go
import numpy as np
import time
import math
import pandas as pd

st.set_page_config(
    page_title="Satellite Link Analysis",
    page_icon="📡",
    layout="wide"
)

st.title("📡 Satellite Communication Link Analysis")
st.caption("Live Orbit | Signal Strength | Doppler | Link Monitoring")

ORBIT_RADIUS = 10
GROUND_X = 0
GROUND_Y = 3
MAX_DISTANCE = 10

if "link_history" not in st.session_state:
    st.session_state.link_history = []

@st.fragment(run_every=1)
def live_link():

    elapsed = time.time()

    angle = (elapsed * 15) % 360

    sat_x = ORBIT_RADIUS * math.cos(math.radians(angle))
    sat_y = ORBIT_RADIUS * math.sin(math.radians(angle))

    distance = math.sqrt(
        (sat_x - GROUND_X)**2 +
        (sat_y - GROUND_Y)**2
    )

    signal = max(
        0,
        min(100, 100 * (MAX_DISTANCE / distance)**2)
    )

    doppler = 25000 * math.cos(math.radians(angle))

    if distance < MAX_DISTANCE:
        status = "CONNECTED"
    else:
        status = "LINK LOST"

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Satellite Distance",
        f"{distance:.2f} Units"
    )

    col2.metric(
        "Signal Strength",
        f"{signal:.1f}%"
    )

    col3.metric(
        "Doppler Shift",
        f"{doppler:.0f} Hz"
    )

    col4.metric(
        "Orbit Angle",
        f"{angle:.1f}°"
    )

    if status == "CONNECTED":
        st.success("📡 Communication Link: CONNECTED")
    else:
        st.error("🔴 Communication Link: LOST")

    theta = np.linspace(0, 2*np.pi, 200)

    orbit_x = ORBIT_RADIUS * np.cos(theta)
    orbit_y = ORBIT_RADIUS * np.sin(theta)

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=[0],
        y=[0],
        mode="markers",
        marker=dict(size=55, color="royalblue"),
        name="Earth"
    ))

    fig.add_trace(go.Scatter(
        x=orbit_x,
        y=orbit_y,
        mode="lines",
        line=dict(color="white", dash="dash"),
        name="Satellite Orbit"
    ))

    fig.add_trace(go.Scatter(
        x=[sat_x],
        y=[sat_y],
        mode="markers",
        marker=dict(size=16, color="yellow"),
        name="Satellite"
    ))

    fig.add_trace(go.Scatter(
        x=[GROUND_X],
        y=[GROUND_Y],
        mode="markers",
        marker=dict(size=14, color="red"),
        name="Ground Station"
    ))

    if status == "CONNECTED":
        fig.add_trace(go.Scatter(
            x=[sat_x, GROUND_X],
            y=[sat_y, GROUND_Y],
            mode="lines",
            line=dict(color="green", width=3),
            name="Communication Link"
        ))

    fig.update_layout(
        title="Live Satellite and Ground Station Link",
        template="plotly_dark",
        height=500,
        xaxis=dict(range=[-12, 12]),
        yaxis=dict(range=[-12, 12], scaleanchor="x")
    )

    st.plotly_chart(fig, use_container_width=True)

    st.session_state.link_history.append({
        "Time": time.strftime("%H:%M:%S"),
        "Distance": distance,
        "Signal": signal,
        "Doppler": doppler
    })

    st.session_state.link_history = (
        st.session_state.link_history[-60:]
    )

    df = pd.DataFrame(st.session_state.link_history)

    st.subheader("📈 Live Communication Graphs")

    st.line_chart(df.set_index("Time")[["Distance"]])

    st.line_chart(df.set_index("Time")[["Signal"]])

    st.line_chart(df.set_index("Time")[["Doppler"]])

live_link()
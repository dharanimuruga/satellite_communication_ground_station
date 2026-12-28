import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
from streamlit_autorefresh import st_autorefresh

st.set_page_config(
    page_title="Satellite Ground Station",
    page_icon="🛰️",
    layout="wide"
)

st.title("🛰️ Satellite Ground Station")
st.caption("Satellite Communication & Telemetry Simulator")

# Auto refresh every second
tick = st_autorefresh(
    interval=1000,
    key="satellite_refresh"
)

# Simulation constants
EARTH_RADIUS = 6371
ORBIT_RADIUS = 6871
FREQUENCY = 2.4e9
LIGHT_SPEED = 3e8
ORBIT_SPEED = 7600

# Satellite orbit position
angle = tick * 0.04

sat_x = ORBIT_RADIUS * np.cos(angle)
sat_y = ORBIT_RADIUS * np.sin(angle)

# Ground station
gx = EARTH_RADIUS
gy = 0

# Distance calculation
dx = sat_x - gx
dy = sat_y - gy

distance = np.sqrt(dx**2 + dy**2)

# Simplified visibility
difference = abs(
    (angle + np.pi) % (2 * np.pi) - np.pi
)

visible = difference <= np.pi / 3

# Signal strength model
signal = 100 * (EARTH_RADIUS / distance)**2

# Approximate Doppler shift
radial_velocity = (
    ORBIT_SPEED * np.sin(angle)
    * EARTH_RADIUS / distance
)

doppler = FREQUENCY * radial_velocity / LIGHT_SPEED

# Simulated data rate
data_rate = 20 * signal / 100 if visible else 0

# Status
status = "LINK AVAILABLE" if visible else "LINK UNAVAILABLE"

# Dashboard metrics
col1, col2, col3, col4 = st.columns(4)

col1.metric("Satellite Altitude", "500 km")
col2.metric("Distance", f"{distance:.1f} km")
col3.metric("Signal Strength", f"{signal:.2f}%")
col4.metric("Data Rate", f"{data_rate:.2f} Mbps")

if visible:
    st.success("🟢 Communication Link Available")
else:
    st.error("🔴 Communication Link Unavailable")

st.subheader("Satellite Orbit Visualization")

theta = np.linspace(0, 2*np.pi, 300)

fig = go.Figure()

# Earth
fig.add_trace(go.Scatter(
    x=EARTH_RADIUS*np.cos(theta),
    y=EARTH_RADIUS*np.sin(theta),
    fill="toself",
    fillcolor="royalblue",
    line=dict(color="blue"),
    name="Earth"
))

# Orbit
fig.add_trace(go.Scatter(
    x=ORBIT_RADIUS*np.cos(theta),
    y=ORBIT_RADIUS*np.sin(theta),
    mode="lines",
    name="Orbit",
    line=dict(color="gray", dash="dash")
))

# Ground station
fig.add_trace(go.Scatter(
    x=[gx],
    y=[gy],
    mode="markers",
    name="Ground Station",
    marker=dict(color="green", size=14, symbol="triangle-up")
))

# Satellite
fig.add_trace(go.Scatter(
    x=[sat_x],
    y=[sat_y],
    mode="markers",
    name="Satellite",
    marker=dict(color="red", size=14)
))

# Communication link
if visible:
    fig.add_trace(go.Scatter(
        x=[gx, sat_x],
        y=[gy, sat_y],
        mode="lines",
        name="Communication Link",
        line=dict(color="yellow", width=4)
    ))

fig.update_layout(
    xaxis_title="X Position (km)",
    yaxis_title="Y Position (km)",
    width=750,
    height=550,
    template="plotly_dark"
)

fig.update_yaxes(scaleanchor="x", scaleratio=1)

st.plotly_chart(fig, use_container_width=True)

# Telemetry history
if "history" not in st.session_state:
    st.session_state.history = []

st.session_state.history.append({
    "Time": tick,
    "Distance": distance,
    "Signal": signal,
    "Doppler": doppler,
    "Data Rate": data_rate
})

st.session_state.history = st.session_state.history[-60:]

df = pd.DataFrame(st.session_state.history)

st.subheader("📡 Live Telemetry Graphs")

c1, c2 = st.columns(2)

with c1:
    st.line_chart(
        df.set_index("Time")[["Signal"]],
        height=300
    )

    st.line_chart(
        df.set_index("Time")[["Distance"]],
        height=300
    )

with c2:
    st.line_chart(
        df.set_index("Time")[["Doppler"]],
        height=300
    )

    st.line_chart(
        df.set_index("Time")[["Data Rate"]],
        height=300
    )

st.subheader("Satellite Telemetry Data")

st.dataframe(
    df.tail(10),
    use_container_width=True
)

st.caption(
    "Educational software simulation. "
    "No real satellite or RF hardware is connected."
)
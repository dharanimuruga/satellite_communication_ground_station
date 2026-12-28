import streamlit as st
import plotly.graph_objects as go
import numpy as np
import time

st.set_page_config(
    page_title="Satellite Live Orbit",
    layout="wide"
)

st.title("🛰️ Animated Satellite Orbit Simulator")
st.caption("Virtual Satellite Tracking & Ground Station Link")

orbit_radius = 10
angle = 0

placeholder = st.empty()

for frame in range(360):

    angle = frame

    sat_x = orbit_radius * np.cos(np.radians(angle))
    sat_y = orbit_radius * np.sin(np.radians(angle))

    theta = np.linspace(0, 2*np.pi, 200)

    orbit_x = orbit_radius * np.cos(theta)
    orbit_y = orbit_radius * np.sin(theta)

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=[0], y=[0],
        mode="markers",
        marker=dict(size=70, color="royalblue"),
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
        marker=dict(size=15, color="yellow"),
        name="Satellite"
    ))

    fig.add_trace(go.Scatter(
        x=[0], y=[3],
        mode="markers",
        marker=dict(size=12, color="red"),
        name="Ground Station"
    ))

    fig.update_layout(
        template="plotly_dark",
        height=550,
        xaxis=dict(range=[-12,12]),
        yaxis=dict(range=[-12,12], scaleanchor="x")
    )

    placeholder.plotly_chart(fig, use_container_width=True)

    st.metric("Satellite Position", f"{angle}°")

    time.sleep(0.1)
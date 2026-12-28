import streamlit as st
import numpy as np
import plotly.graph_objects as go
import time

st.set_page_config(
    page_title="Satellite Orbit Tracker",
    layout="wide"
)

st.title("🛰️ Satellite Orbit & Ground Station Tracker")

st.write("Real-time orbital visualization - Educational Simulation")

orbit_radius = 10
earth_radius = 3

angle = st.slider(
    "Satellite Orbit Position",
    0, 360, 45
)

theta = np.linspace(0, 2*np.pi, 200)

orbit_x = orbit_radius * np.cos(theta)
orbit_y = orbit_radius * np.sin(theta)

sat_x = orbit_radius * np.cos(np.radians(angle))
sat_y = orbit_radius * np.sin(np.radians(angle))

fig = go.Figure()

# Earth
fig.add_trace(go.Scatter(
    x=[0], y=[0],
    mode="markers",
    marker=dict(
        size=70,
        color="royalblue"
    ),
    name="Earth"
))

# Orbit
fig.add_trace(go.Scatter(
    x=orbit_x,
    y=orbit_y,
    mode="lines",
    line=dict(
        color="white",
        dash="dash"
    ),
    name="Orbit"
))

# Satellite
fig.add_trace(go.Scatter(
    x=[sat_x],
    y=[sat_y],
    mode="markers",
    marker=dict(
        size=15,
        color="yellow"
    ),
    name="Satellite"
))

# Ground Station
fig.add_trace(go.Scatter(
    x=[0],
    y=[earth_radius],
    mode="markers",
    marker=dict(
        size=12,
        color="red"
    ),
    name="Ground Station"
))

fig.update_layout(
    title="Satellite Orbit Simulation",
    template="plotly_dark",
    xaxis=dict(
        range=[-12, 12],
        zeroline=False
    ),
    yaxis=dict(
        range=[-12, 12],
        zeroline=False,
        scaleanchor="x"
    ),
    height=600
)

st.plotly_chart(fig, use_container_width=True)

st.metric("Satellite Orbit Angle", f"{angle}°")

st.success("Orbit Visualization Ready")
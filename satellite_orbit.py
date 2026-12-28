import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# Satellite orbit simulation
earth_radius = 1.0
orbit_radius = 2.5

# Ground station position
station_angle = 0

# Satellite orbit path
orbit = np.linspace(0, 2 * np.pi, 300)
orbit_x = orbit_radius * np.cos(orbit)
orbit_y = orbit_radius * np.sin(orbit)

fig, ax = plt.subplots(figsize=(8, 8))

ax.set_xlim(-3.2, 3.2)
ax.set_ylim(-3.2, 3.2)
ax.set_aspect("equal")
ax.set_title("Satellite Orbit & Ground Station Simulator")
ax.set_xlabel("X Position")
ax.set_ylabel("Y Position")
ax.grid(True)

# Earth
earth = plt.Circle(
    (0, 0), earth_radius,
    color="royalblue", alpha=0.8
)
ax.add_patch(earth)

ax.text(0, 0, "EARTH", color="white",
        ha="center", va="center", fontsize=14)

# Satellite orbit
ax.plot(orbit_x, orbit_y, "--",
        color="gray", label="Satellite Orbit")

# Ground station
station_x = earth_radius * np.cos(station_angle)
station_y = earth_radius * np.sin(station_angle)

ax.plot(station_x, station_y, "g^",
        markersize=12, label="Ground Station")

# Satellite marker
satellite, = ax.plot([], [], "ro",
                     markersize=12, label="Satellite")

# Communication link
link, = ax.plot([], [], "y-",
                 linewidth=2, label="Communication Link")

status_text = ax.text(
    -3, 2.9, "",
    fontsize=12,
    fontweight="bold"
)

ax.legend(loc="lower right")


def update(frame):

    angle = frame * 0.04

    sat_x = orbit_radius * np.cos(angle)
    sat_y = orbit_radius * np.sin(angle)

    satellite.set_data([sat_x], [sat_y])

    # Angular distance from ground station
    difference = abs((angle + np.pi) % (2 * np.pi) - np.pi)

    # Simplified visibility condition
    visible = difference <= np.pi / 3

    if visible:

        link.set_data(
            [station_x, sat_x],
            [station_y, sat_y]
        )

        status_text.set_text(
            "COMMUNICATION: AVAILABLE"
        )

        status_text.set_color("green")

    else:

        link.set_data([], [])

        status_text.set_text(
            "COMMUNICATION: NOT AVAILABLE"
        )

        status_text.set_color("red")

    return satellite, link, status_text


animation = FuncAnimation(
    fig,
    update,
    frames=300,
    interval=50,
    blit=False
)

plt.show()
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# Satellite communication simulation

EARTH_RADIUS = 6371  # km
ALTITUDE = 500       # Satellite altitude in km
ORBIT_RADIUS = EARTH_RADIUS + ALTITUDE

FREQUENCY = 2.4e9    # 2.4 GHz
LIGHT_SPEED = 3e8    # m/s
ORBIT_SPEED = 7600   # m/s

GROUND_STATION_ANGLE = 0

time = np.arange(0, 300, 1)

distance_data = []
signal_data = []
doppler_data = []
data_rate_data = []

fig, axes = plt.subplots(2, 2, figsize=(12, 8))

fig.suptitle(
    "Satellite Communication Link Simulator",
    fontsize=16
)

ax1, ax2 = axes[0]
ax3, ax4 = axes[1]

for ax in axes.flat:
    ax.grid(True)

ax1.set_title("Satellite Distance")
ax1.set_ylabel("Distance (km)")

ax2.set_title("Signal Strength")
ax2.set_ylabel("Relative Signal Strength (%)")

ax3.set_title("Doppler Frequency Shift")
ax3.set_ylabel("Frequency Shift (Hz)")

ax4.set_title("Data Transmission Rate")
ax4.set_ylabel("Data Rate (Mbps)")

distance_line, = ax1.plot([], [], "b-")
signal_line, = ax2.plot([], [], "g-")
doppler_line, = ax3.plot([], [], "r-")
rate_line, = ax4.plot([], [], "m-")

status_text = fig.text(
    0.5, 0.02, "",
    ha="center",
    fontsize=13,
    fontweight="bold"
)


def update(frame):

    angle = frame * 0.04

    # Ground station position
    gx = EARTH_RADIUS
    gy = 0

    # Satellite position
    sx = ORBIT_RADIUS * np.cos(angle)
    sy = ORBIT_RADIUS * np.sin(angle)

    # Distance between satellite and station
    dx = sx - gx
    dy = sy - gy

    distance = np.sqrt(dx**2 + dy**2)

    # Simplified visibility
    difference = abs(
        (angle + np.pi) % (2 * np.pi) - np.pi
    )

    visible = difference <= np.pi / 3

    # Relative signal strength
    signal = 100 * (EARTH_RADIUS / distance)**2

    # Relative radial velocity for Doppler model
    radial_velocity = (
        ORBIT_SPEED * np.sin(angle)
        * EARTH_RADIUS / distance
    )

    # Doppler frequency shift
    doppler = (
        FREQUENCY * radial_velocity / LIGHT_SPEED
    )

    # Simulated data rate
    data_rate = 20 * signal / 100

    distance_data.append(distance)
    signal_data.append(signal)
    doppler_data.append(doppler)
    data_rate_data.append(data_rate)

    x = time[:len(distance_data)]

    distance_line.set_data(x, distance_data)
    signal_line.set_data(x, signal_data)
    doppler_line.set_data(x, doppler_data)
    rate_line.set_data(x, data_rate_data)

    for ax in axes.flat:
        ax.relim()
        ax.autoscale_view()

    if visible:
        status_text.set_text(
            "GROUND STATION LINK: AVAILABLE"
        )
        status_text.set_color("green")
    else:
        status_text.set_text(
            "GROUND STATION LINK: UNAVAILABLE"
        )
        status_text.set_color("red")

    return (
        distance_line,
        signal_line,
        doppler_line,
        rate_line,
        status_text
    )


animation = FuncAnimation(
    fig,
    update,
    frames=300,
    interval=100,
    blit=False
)

plt.tight_layout()
plt.show()
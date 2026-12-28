🛰️ Satellite Communication Link & Ground Station Simulator

📌 Project Overview

This project is a software-based Satellite Communication Link and Ground Station Simulator developed using Python, Streamlit, ESP32, Wokwi, and MQTT.

It simulates satellite orbit tracking, communication link analysis, ESP32 telemetry generation, and live ground station monitoring.

The system demonstrates how satellite telemetry data can be generated, transmitted, received, visualized, and recorded through a virtual ground station.

🎯 Objectives

- Simulate satellite orbit and ground station tracking.
- Analyze virtual satellite communication link parameters.
- Monitor simulated telemetry values.
- Generate ESP32 sensor telemetry using Wokwi.
- Transmit telemetry data through MQTT.
- Display real-time telemetry using a Python dashboard.
- Store telemetry history and export records as CSV.

🛠️ Technologies Used

- Python
- Streamlit
- Plotly
- Matplotlib
- ESP32
- Arduino IDE
- Wokwi Simulation
- MQTT Protocol
- Pandas

⚙️ Project Modules

1. Satellite Orbit Tracking

Visualizes the virtual satellite orbit, Earth, and ground station using Python.

2. Communication Link Analysis

Displays simulated communication parameters such as:

- Virtual satellite distance
- Approximate Doppler shift
- Signal strength
- Data rate

3. ESP32 Telemetry Simulation

Uses a virtual ESP32 in Wokwi to generate simulated telemetry values such as:

- Temperature
- Battery voltage
- Solar level
- Signal strength
- Satellite status

4. MQTT Telemetry Communication

Publishes virtual ESP32 telemetry using MQTT and receives the data through a Python ground station receiver.

5. Ground Station Dashboard

Displays telemetry values, satellite status, orbit visualization, and communication link information through a Streamlit dashboard.

6. Telemetry Data Logger

Records received telemetry data, displays historical records, and supports CSV export.
### Project Screenshots

- **Satellite Orbit:** [![Satellite Orbit](screenshots/satellite_orbit.png)](screenshots/satellite_orbit.png)
- **Communication Link Analysis:** [![Communication Link Analysis](screenshots/link_analysis.png)](screenshots/link_analysis.png)
- **ESP32 Wokwi Simulation:** [![ESP32 Wokwi Simulation](screenshots/esp32_wokwi_simulation.png)](screenshots/esp32_wokwi_simulation.png)
-


🚀 Project Applications

- Satellite communication learning
- Ground station telemetry monitoring
- Embedded systems and IoT simulation
- Communication system visualization
- Educational aerospace projects

📈 Future Enhancements

- Real satellite telemetry integration
- Advanced communication link modeling
- Improved ground station interface
- Hardware-based ESP32 telemetry testing
- Additional telemetry analysis features

👩‍💻 Developed By

Dharani

B.E. Electronics and Communication Engineering

Government College of Engineering, Thanjavur

📝 Disclaimer

This project is an educational virtual prototype. Satellite orbit, communication parameters, and ESP32 telemetry values are simulated. It does not represent a real satellite communication link or actual satellite telemetry.

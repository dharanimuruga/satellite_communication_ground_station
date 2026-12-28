import paho.mqtt.client as mqtt
import json

BROKER = "broker.hivemq.com"
PORT = 1883
TOPIC = "satellite/demo/telemetry"

def on_connect(client, userdata, flags, reason_code, properties):
    print("Ground Station Connected to MQTT!")
    client.subscribe(TOPIC)
    print("Waiting for Satellite Telemetry...")

def on_message(client, userdata, msg):
    try:
        data = json.loads(msg.payload.decode())

        print("\n========== SATELLITE ==========")
        print("Temperature:", data["temperature"], "C")
        print("Battery:", data["battery"], "V")
        print("Solar:", data["solar"], "%")
        print("Signal:", data["signal"], "%")
        print("Status:", data["status"])
        print("==============================")

    except Exception as e:
        print("Telemetry Error:", e)

client = mqtt.Client(
    mqtt.CallbackAPIVersion.VERSION2,
    client_id="satellite-groundstation-demo"
)

client.on_connect = on_connect
client.on_message = on_message

client.connect(BROKER, PORT, 60)

print("Starting Ground Station Receiver...")

client.loop_forever()
#include <WiFi.h>
#include <PubSubClient.h>
#include <DHT.h>

// Sensors
#define DHTPIN 4
#define DHTTYPE DHT22

#define LDR_PIN 34
#define SIGNAL_PIN 35

// LEDs
#define GREEN_LED 18
#define YELLOW_LED 19
#define RED_LED 21

DHT dht(DHTPIN, DHTTYPE);

WiFiClient espClient;
PubSubClient client(espClient);

// Wokwi WiFi
const char* ssid = "Wokwi-GUEST";
const char* password = "";

// Public MQTT broker for demonstration
const char* mqtt_server = "broker.hivemq.com";

// Demo topic
const char* topic = "satellite/demo/telemetry";

float temperature = 25;
float batteryVoltage = 8.2;
float solarLevel = 0;
float signalStrength = 0;

String satelliteStatus = "NORMAL";

unsigned long previousMillis = 0;
bool ledState = false;

void setup() {

  Serial.begin(115200);

  dht.begin();

  pinMode(GREEN_LED, OUTPUT);
  pinMode(YELLOW_LED, OUTPUT);
  pinMode(RED_LED, OUTPUT);

  Serial.println("SATELLITE TELEMETRY");

  WiFi.begin(ssid, password);

  Serial.print("Connecting WiFi");

  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }

  Serial.println("\nWiFi Connected!");

  client.setServer(mqtt_server, 1883);

  Serial.println("Connecting MQTT...");
}

void reconnect() {

  while (!client.connected()) {

    if (client.connect("SatelliteESP32Demo")) {

      Serial.println("MQTT Connected!");

    } else {

      Serial.print("MQTT failed: ");
      Serial.println(client.state());

      delay(2000);
    }
  }
}

void loop() {

  if (!client.connected()) {
    reconnect();
  }

  client.loop();

  float temp = dht.readTemperature();

  if (!isnan(temp)) {
    temperature = temp;
  }

  int ldrValue = analogRead(LDR_PIN);

  solarLevel = map(ldrValue, 0, 4095, 0, 100);

  int potValue = analogRead(SIGNAL_PIN);

  signalStrength = map(potValue, 0, 4095, 0, 100);

  batteryVoltage = 7.5 + solarLevel / 100.0;

  if (temperature < 40 &&
      batteryVoltage >= 8.0 &&
      signalStrength >= 60) {

    satelliteStatus = "NORMAL";

    digitalWrite(GREEN_LED, HIGH);
    digitalWrite(YELLOW_LED, LOW);
    digitalWrite(RED_LED, LOW);

  }

  else if (temperature < 60 &&
           batteryVoltage >= 7.5 &&
           signalStrength >= 30) {

    satelliteStatus = "WARNING";

    digitalWrite(GREEN_LED, LOW);
    digitalWrite(RED_LED, LOW);

    if (millis() - previousMillis >= 400) {
      previousMillis = millis();
      ledState = !ledState;
      digitalWrite(YELLOW_LED, ledState);
    }

  }

  else {

    satelliteStatus = "LOW_LINK";

    digitalWrite(GREEN_LED, LOW);
    digitalWrite(YELLOW_LED, LOW);

    if (millis() - previousMillis >= 400) {
      previousMillis = millis();
      ledState = !ledState;
      digitalWrite(RED_LED, ledState);
    }
  }

  // JSON telemetry packet
  char payload[200];

  snprintf(payload, sizeof(payload),
    "{\"temperature\":%.2f,"
    "\"battery\":%.2f,"
    "\"solar\":%.2f,"
    "\"signal\":%.2f,"
    "\"status\":\"%s\"}",
    temperature,
    batteryVoltage,
    solarLevel,
    signalStrength,
    satelliteStatus.c_str()
  );

  client.publish(topic, payload);

  Serial.println(payload);

  delay(2000);
}
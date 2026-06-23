#include <WiFi.h>
#include <HTTPClient.h>
#include <WiFiManager.h>

#define SENSOR_PIN 34
#define RED_LED 27
#define BUZZER 14

void setup() {

  Serial.begin(115200);

  pinMode(RED_LED, OUTPUT);
  pinMode(BUZZER, OUTPUT);

  WiFiManager wm;

bool res;

res = wm.autoConnect("FloodMonitor_AP");

if(!res) {
    Serial.println("Failed to connect");
    ESP.restart();
}
else {
    Serial.println("Connected!");
}
  Serial.println("\nWiFi Connected");
}

void loop() {

  int waterLevel = analogRead(SENSOR_PIN);

  String status;

  if (waterLevel < 500) {

    status = "SAFE";

    digitalWrite(RED_LED, LOW);
    digitalWrite(BUZZER, LOW);

  }
  else if (waterLevel < 1800) {

    status = "WARNING";

    digitalWrite(RED_LED, HIGH);
    digitalWrite(BUZZER, LOW);

  }
  else {

    status = "DANGER";

    digitalWrite(RED_LED, HIGH);
    digitalWrite(BUZZER, HIGH);
  }

  Serial.print("Level: ");
  Serial.print(waterLevel);
  Serial.print(" Status: ");
  Serial.println(status);

  if (WiFi.status() == WL_CONNECTED) {

    HTTPClient http;

    http.begin(
      "https://smart-flood-monitoring-s-20776-default-rtdb.asia-southeast1.firebasedatabase.app/sensor.json"
    );

    http.addHeader("Content-Type", "application/json");

    String json =
      "{\"water_level\":" +
      String(waterLevel) +
      ",\"status\":\"" +
      status +
      "\"}";

    int response = http.PUT(json);

    Serial.print("Firebase Response: ");
    Serial.println(response);

    http.end();
  }

  delay(200);
}
#include <DHT.h>

#define DHTPIN 4
#define DHTTYPE DHT11
#define MQ135_PIN 34
#define LED_PIN 2
#define BUZZER_PIN 5

#define POOR_GAS_THRESHOLD 600
#define MODERATE_GAS_THRESHOLD 400

DHT dht(DHTPIN, DHTTYPE);

unsigned long lastReadingMs = 0;
const unsigned long readingIntervalMs = 10000;

void setup() {
  Serial.begin(115200);
  pinMode(LED_PIN, OUTPUT);
  pinMode(BUZZER_PIN, OUTPUT);
  digitalWrite(LED_PIN, LOW);
  digitalWrite(BUZZER_PIN, LOW);

  dht.begin();
  analogReadResolution(12);
  analogSetPinAttenuation(MQ135_PIN, ADC_11db);

  Serial.println(
    "temperature_c,humidity_percent,mq135_raw,mq135_voltage,air_quality_category"
  );
}

void loop() {
  unsigned long now = millis();
  if (now - lastReadingMs < readingIntervalMs) {
    return;
  }
  lastReadingMs = now;

  float temperature = dht.readTemperature();
  float humidity = dht.readHumidity();
  int mq135Raw = analogRead(MQ135_PIN);
  float mq135Voltage = mq135Raw * (3.3f / 4095.0f);

  if (isnan(temperature) || isnan(humidity)) {
    Serial.println("NaN,NaN," + String(mq135Raw) + "," +
                   String(mq135Voltage, 3) + ",Unknown");
  } else {
    String category = "Good";
    if (mq135Raw >= POOR_GAS_THRESHOLD) {
      category = "Poor";
    } else if (mq135Raw >= MODERATE_GAS_THRESHOLD) {
      category = "Moderate";
    }

    Serial.println(
      String(temperature, 1) + "," + String(humidity, 1) + "," +
      String(mq135Raw) + "," + String(mq135Voltage, 3) + "," + category
    );

    bool poorAir = mq135Raw >= POOR_GAS_THRESHOLD;
    digitalWrite(LED_PIN, poorAir ? HIGH : LOW);
    digitalWrite(BUZZER_PIN, poorAir ? HIGH : LOW);
  }
}
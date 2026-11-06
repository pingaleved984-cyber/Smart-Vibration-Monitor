
#include <Arduino.h>

void setup() {
    Serial.begin(9600);
    pinMode(LED_BUILTIN, OUTPUT);

    Serial.println("Smart Vibration Monitor");
    Serial.println("Arduino setup is starting...");
}

void loop() {
    digitalWrite(LED_BUILTIN, HIGH);
    Serial.println("System status: RUNNING");
    delay(1000);

    digitalWrite(LED_BUILTIN, LOW);
    delay(1000);
}

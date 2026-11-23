
#include <Arduino.h>
#include <Wire.h>

const byte MPU_ADDR = 0x68;
const int MOTOR_IN1 = 5;
const int MOTOR_IN2 = 6;
const unsigned long SAMPLE_INTERVAL_US = 10000; // 100 Hz

void setup() {
    Serial.begin(115200);
    Wire.begin();

    // Start motor continuously
    pinMode(MOTOR_IN1, OUTPUT);
    pinMode(MOTOR_IN2, OUTPUT);
    digitalWrite(MOTOR_IN1, HIGH);
    digitalWrite(MOTOR_IN2, LOW);

    // Wake up MPU6050
    Wire.beginTransmission(MPU_ADDR);
    Wire.write(0x6B);
    Wire.write(0x00);
    Wire.endTransmission();

    // Set accelerometer range to +/- 2g
    Wire.beginTransmission(MPU_ADDR);
    Wire.write(0x1C);
    Wire.write(0x00);
    Wire.endTransmission();

    // Configure low-pass filter
    Wire.beginTransmission(MPU_ADDR);
    Wire.write(0x1A);
    Wire.write(0x03);
    Wire.endTransmission();

    // Set sample rate
    Wire.beginTransmission(MPU_ADDR);
    Wire.write(0x19);
    Wire.write(0x09);
    Wire.endTransmission();

    delay(1000);

    Serial.println("Time_us,Ax_g,Ay_g,Az_g");
}

void loop() {
    static unsigned long nextSample = micros();

    while ((long)(micros() - nextSample) < 0) {
    }

    nextSample += SAMPLE_INTERVAL_US;

    Wire.beginTransmission(MPU_ADDR);
    Wire.write(0x3B);
    Wire.endTransmission(false);

    Wire.requestFrom(MPU_ADDR, (byte)6, (byte)true);

    if (Wire.available() == 6) {
        int16_t ax = (int16_t)((Wire.read() << 8) | Wire.read());
        int16_t ay = (int16_t)((Wire.read() << 8) | Wire.read());
        int16_t az = (int16_t)((Wire.read() << 8) | Wire.read());

        float Ax = ax / 16384.0;
        float Ay = ay / 16384.0;
        float Az = az / 16384.0;

        Serial.print(micros());
        Serial.print(",");
        Serial.print(Ax, 4);
        Serial.print(",");
        Serial.print(Ay, 4);
        Serial.print(",");
        Serial.println(Az, 4);
    }
}

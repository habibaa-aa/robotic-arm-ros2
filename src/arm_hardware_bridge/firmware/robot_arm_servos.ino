#include <Servo.h>

Servo servo1;
Servo servo2;

const int SERVO1_PIN = 6;
const int SERVO2_PIN = 7;

void setup() {
  Serial.begin(115200);

  servo1.attach(SERVO1_PIN);
  servo2.attach(SERVO2_PIN);

  servo1.write(90);
  servo2.write(90);
}

void loop() {
  if (Serial.available()) {
    String data = Serial.readStringUntil('\n');

    int commaIndex = data.indexOf(',');

    if (commaIndex > 0) {
      int angle1 = data.substring(0, commaIndex).toInt();
      int angle2 = data.substring(commaIndex + 1).toInt();

      angle1 = constrain(angle1, 0, 180);
      angle2 = constrain(angle2, 0, 180);

      servo1.write(angle1);
      servo2.write(angle2);
    }
  }
}

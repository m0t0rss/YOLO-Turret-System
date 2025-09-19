#include <ESP32Servo.h> // не міняти  
#include <ArduinoJson.h>

Servo servoX;
Servo servoY;

int currentX = 90;
int currentY = 90;
int delayBetweenSteps = 20; // швидкість роботи серво

const int shotPin = 15;

void setup() {
  Serial.begin(250000);
  Serial2.begin(115200, SERIAL_8N1, 13, 12); // RX=13, TX=12

  pinMode(shotPin, OUTPUT);
  digitalWrite(shotPin, LOW);

  servoX.attach(2); // Пін для X
  servoY.attach(4); // Пін для Y

  servoX.write(currentX);
  servoY.write(currentY);

  Serial.println("🟢 ESP32 Incremental Smooth Servo Control Ready");
}

void loop() {
  if (Serial2.available()) {
    String input = Serial2.readStringUntil('\n');
    input.trim();

    StaticJsonDocument<200> doc;
    DeserializationError error = deserializeJson(doc, input);

    if (error) {
      Serial.print("❌ JSON error: ");
      Serial.println(error.c_str());
      return;
    }

    int deltaX = 0;
    int deltaY = 0;
    float angleX = 0;
    float angleY = 0;

    if (doc.containsKey("angle_x")) {
      angleX = doc["angle_x"].as<float>();
      deltaX = -round(angleX); // Інвертуємо X
    }

    if (doc.containsKey("angle_y")) {
      angleY = doc["angle_y"].as<float>();
      deltaY = -round(angleY); // Інвертуємо Y
    }

    // Вивід отриманих кутів
    Serial.print("📡 Отримано кути => X: ");
    Serial.print(angleX);
    Serial.print("° | Y: ");
    Serial.print(angleY);
    Serial.print("° | Інвертовані дельти => X: ");
    Serial.print(deltaX);
    Serial.print(" | Y: ");
    Serial.println(deltaY);

    if (doc.containsKey("delay")) {
      delayBetweenSteps = constrain(doc["delay"].as<int>(), 1, 200);
      Serial.print("⏱ Встановлено затримку: ");
      Serial.println(delayBetweenSteps);
    }

    moveIncremental(deltaX, deltaY);

    if (doc.containsKey("shot") && doc["shot"] == true) {
      digitalWrite(shotPin, HIGH);
      delay(200);
      digitalWrite(shotPin, LOW);
      Serial.println("💥 SHOT FIRED!");
    }
  }
}

void moveIncremental(int deltaX, int deltaY) {
  int targetX = constrain(currentX + deltaX, 0, 180);
  int targetY = constrain(currentY + deltaY, 0, 180);

  Serial.print("🎯 Ціль => X: ");
  Serial.print(targetX);
  Serial.print("° | Y: ");
  Serial.print(targetY);
  Serial.println("°");

  while (currentX != targetX || currentY != targetY) {
    if (currentX < targetX) currentX++;
    else if (currentX > targetX) currentX--;

    if (currentY < targetY) currentY++;
    else if (currentY > targetY) currentY--;

    servoX.write(currentX);
    servoY.write(currentY);

    Serial.print("🔄 Поточна позиція => X: ");
    Serial.print(currentX);
    Serial.print("° | Y: ");
    Serial.print(currentY);
    Serial.println("°");

    delay(delayBetweenSteps);
  }

  Serial.print("✅ Фінальна позиція => X: ");
  Serial.print(currentX);
  Serial.print("° | Y: ");
  Serial.println(currentY);
  Serial.println("----------------------------------");
}
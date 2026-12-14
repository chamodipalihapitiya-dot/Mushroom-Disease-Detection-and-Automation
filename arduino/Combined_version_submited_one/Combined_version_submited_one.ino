#include <Arduino.h>

// Define pin numbers for X axis
#define X_EN   8
#define X_DIR  5
#define X_STP  2

// Define pin numbers for Y axis
#define Y_EN   8
#define Y_DIR  6
#define Y_STP  3

// Define pin numbers for Z axis
#define Z_EN   8
#define Z_DIR  7
#define Z_STP  4

// A4988 stepper motor driver
int delayTime = 350; // Adjust delay time for different speeds

void step(boolean dir, byte dirPin, byte stepperPin, int steps) {
  digitalWrite(dirPin, dir);
  delay(100);
  for (int i = 0; i < steps; i++) {
    digitalWrite(stepperPin, HIGH);
    delayMicroseconds(delayTime);
    digitalWrite(stepperPin, LOW);
    delayMicroseconds(delayTime);
  }
}

void setup() {
  Serial.begin(9600); // Initialize serial communication

  // Setup pin modes for X axis
  pinMode(X_DIR, OUTPUT); pinMode(X_STP, OUTPUT);
  pinMode(X_EN, OUTPUT); digitalWrite(X_EN, LOW);

  // Setup pin modes for Y axis
  pinMode(Y_DIR, OUTPUT); pinMode(Y_STP, OUTPUT);
  pinMode(Y_EN, OUTPUT); digitalWrite(Y_EN, LOW);

  // Setup pin modes for Z axis
  pinMode(Z_DIR, OUTPUT); pinMode(Z_STP, OUTPUT);
  pinMode(Z_EN, OUTPUT); digitalWrite(Z_EN, LOW);
}

void loop() {
  // Check for incoming serial data
  if (Serial.available() > 0) {
    String msg = Serial.readString();

    if (msg == "I") {
      // Move Z motor 90000.0 distance
      digitalWrite(Z_EN, LOW); // Enable Z axis
      step(false, Z_DIR, Z_STP, 90000); // Steps for 33.0 distance
      digitalWrite(Z_EN, HIGH); // Disable Z axis
      Serial.println("Z axis 33.0 movement complete.");

      delay(3500); // Delay for 15000ms
      Serial.println("Z axis movement complete.");

      // Move Z motor back 90000.0 distance
      digitalWrite(Z_EN, LOW); // Enable Z axis
      step(true, Z_DIR, Z_STP, 90000); // Steps for 33.0 distance
      digitalWrite(Z_EN, HIGH); // Disable Z axis
      Serial.println("Z axis 33.0 counter movement complete.");

      delay(3500); // Delay for 15000ms
      Serial.println("Z axis return stop complete.");
    }
  }

  delay(400); // Delay for 400ms

  // Move X motor 8.25 distance
  digitalWrite(X_EN, LOW); // Enable X axis
  step(true, X_DIR, X_STP, 25250); // Steps for 8.25 distance
  digitalWrite(X_EN, HIGH); // Disable X axis
  Serial.println("X axis first movement complete.");

  delay(40000); // Delay for 40000ms
  Serial.println("X axis first stop complete.");

  // Move X motor 8.25 distance
  digitalWrite(X_EN, LOW); // Enable X axis
  step(true, X_DIR, X_STP, 25250); // Steps for 8.25 distance
  digitalWrite(X_EN, HIGH); // Disable X axis
  Serial.println("X axis second movement complete.");

  delay(35000); // Delay for 35000ms
  Serial.println("X axis second stop complete.");

  // Move X motor 8.25 distance
  digitalWrite(X_EN, LOW); // Enable X axis
  step(true, X_DIR, X_STP, 11250); // Steps for 8.25 distance
  digitalWrite(X_EN, HIGH); // Disable X axis
  Serial.println("X axis third movement complete.");

  delay(40000); // Delay for 40000ms
  Serial.println("X axis third stop complete.");

  // Move Y motor 900.0 distance
  digitalWrite(Y_EN, LOW); // Enable Z axis
  step(true, Y_DIR, Y_STP, 900); // Steps for 900 distance
  digitalWrite(Y_EN, HIGH); // Disable Z axis
  Serial.println("Y axis movement complete.");

  delay(3500); // Delay for 3500ms
  Serial.println("Z axis stop movement complete.");

 // Move Y motor 900.0 distance
  digitalWrite(Y_EN, LOW); // Enable Z axis
  step(true, Y_DIR, Y_STP, 900); // Steps for 900 distance
  digitalWrite(Y_EN, HIGH); // Disable Z axis
  Serial.println("Y axis movement complete.");

  delay(3500); // Delay for 3500ms
  Serial.println("Z axis stop movement complete.");

  // Move X motor 33.0 distance
  digitalWrite(X_EN, LOW); // Enable X axis
  step(false, X_DIR, X_STP, 33000); // Steps for 33.0 distance
  digitalWrite(X_EN, HIGH); // Disable X axis
  Serial.println("X axis returning movement complete.");

  delay(4000); // Delay for 4000ms
}

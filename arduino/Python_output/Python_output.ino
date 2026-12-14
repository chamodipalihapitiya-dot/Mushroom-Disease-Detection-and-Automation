// Define pin numbers for Z axis
#define Z_EN   8
#define Z_DIR  5
#define Z_STP  2


//A498
int delayTime = 300;

void step(boolean dir, byte dirPin, byte stepperPin, int steps)
{
  digitalWrite(dirPin, dir);
  delay(100);
  for (int i = 0; i< steps; i++)
  {
    digitalWrite(stepperPin, HIGH);
    delayMicroseconds(delayTime);
    digitalWrite(stepperPin, LOW);
    delayMicroseconds(delayTime);
  }
}
void setup() {
  Serial.begin(9600);
  pinMode(Z_DIR, OUTPUT); pinMode(Z_STP,OUTPUT);
  pinMode(Z_EN, OUTPUT);
  digitalWrite(Z_EN,LOW);

}

void loop() {
  if (Serial.available() > 0){
    String msg = Serial.readString();

  if (msg == "I"){
    // Move Z motor 90000.0 distance
  digitalWrite(Z_EN, LOW); // Enable X axis
  step(false, Z_DIR, Z_STP, 90000); // Steps for 33.0 distance
  digitalWrite(Z_EN, HIGH); // Disable X axis
  Serial.println("Z axis 33.0 movement complete.");

  delay(3500); // Delay for 15000ms
  Serial.println("Z axis movement complete.");

   // Move Z motor 90000.0 distance
  digitalWrite(Z_EN, LOW); // Enable X axis
  step(true, Z_DIR, Z_STP, 90000); // Steps for 33.0 distance
  digitalWrite(Z_EN, HIGH); // Disable X axis
  Serial.println("Z axis 33.0  counter movement complete.");

  delay(3500); // Delay for 15000ms
  Serial.println("Z axis return stop complete.");
  }
   
    }
 }

// Lab 4 for the ESP32 in Wokwi: copy sketch.ino, door.h and diagram.json into a new ESP32 project
#include "door.h"
const int CARD = 13, REX = 12, CONTACT = 14, FIRE = 27, RESET = 26, LOCK = 25, ALARM = 33;
Door door; bool last = false;
void setup() { Serial.begin(115200); for (int p : {CARD, REX, CONTACT, FIRE, RESET}) pinMode(p, INPUT_PULLUP); pinMode(LOCK, OUTPUT); pinMode(ALARM, OUTPUT); }
void loop() {
  bool pressed = !digitalRead(CARD) || !digitalRead(REX), grant = pressed && !last; last = pressed;
  door.update(millis(), grant, digitalRead(CONTACT), !digitalRead(FIRE), !digitalRead(RESET));   // the contact is open = HIGH
  digitalWrite(LOCK, door.locked); digitalWrite(ALARM, door.forced || door.held);
  static int old = -1; int s = door.locked | door.forced << 1 | door.held << 2; if (s != old) { old = s; Serial.printf("locked %d  forced %d  held %d\n", door.locked, door.forced, door.held); }
  delay(20);
}

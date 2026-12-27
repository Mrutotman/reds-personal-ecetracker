// Lab 4: the brain of a door controller. The same file runs in the test on your PC and in the ESP32.
#pragma once
#include <stdint.h>

// ================= your work 1: a card reader sends 26 bits (Wiegand) =================
// bit 25 (first): even parity over the 12 bits after it. bits 24-17: facility. bits 16-1: card. bit 0 (last): odd parity over the 12 bits before it.
// Return false if a parity bit is wrong.
inline bool wiegand(uint32_t raw, uint8_t &facility, uint16_t &card) {
  facility = 0; card = 0;
  return true;
}

// ================= your work 2: the rules of the door =================
struct Door {
  static const uint32_t UNLOCK_MS = 5000, HELD_MS = 30000;
  bool locked = true, forced = false, held = false;      // outputs
  bool wasOpen = false, allowed = false; uint32_t tGrant = 0, tOpen = 0;

  // now: time in ms. grant: a good card or the exit button (true for one call). open: the door contact. fire: signal of the fire panel. reset: key of the guard
  void update(uint32_t now, bool grant, bool open, bool fire, bool reset) {
    // write here. Rules:
    // 1. grant unlocks the door for 5 s. When the door was opened and closes again, it locks at once.
    // 2. The door opens without a grant (and without fire): forced = true, until reset.
    // 3. The door is open for 30 s: held = true, until it closes.
    // 4. Fire: unlocked as long as the signal is there. No alarms.
    if (grant) locked = false;
    wasOpen = open;
  }
};

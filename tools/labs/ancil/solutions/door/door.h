// Lab 4: the brain of a door controller. The same file runs in the test on your PC and in the ESP32.
#pragma once
#include <stdint.h>

// ================= your work 1: a card reader sends 26 bits (Wiegand) =================
// bit 25 (first): even parity over the 12 bits after it. bits 24-17: facility. bits 16-1: card. bit 0 (last): odd parity over the 12 bits before it.
// Return false if a parity bit is wrong.
inline bool wiegand(uint32_t raw, uint8_t &facility, uint16_t &card) {
  int a = 0, b = 0;
  for (int i = 13; i < 26; i++) a += (raw >> i) & 1;
  for (int i = 0; i < 13; i++) b += (raw >> i) & 1;
  facility = (raw >> 17) & 0xff; card = (raw >> 1) & 0xffff;
  return a % 2 == 0 && b % 2 == 1;
}

// ================= your work 2: the rules of the door =================
struct Door {
  static const uint32_t UNLOCK_MS = 5000, HELD_MS = 30000;
  bool locked = true, forced = false, held = false;      // outputs
  bool wasOpen = false, allowed = false; uint32_t tGrant = 0, tOpen = 0;

  // now: time in ms. grant: a good card or the exit button (true for one call). open: the door contact. fire: signal of the fire panel. reset: key of the guard
  void update(uint32_t now, bool grant, bool open, bool fire, bool reset) {
    if (reset) forced = false;
    if (grant && !open) { allowed = true; tGrant = now; }
    if (allowed && !open && !wasOpen && now - tGrant >= UNLOCK_MS) allowed = false;   // nobody came
    if (open && !wasOpen) { tOpen = now; if (!allowed && !fire) forced = true; }
    if (!open && wasOpen) allowed = grant;                                            // closed again: lock at once
    held = open && !fire && now - tOpen >= HELD_MS;
    locked = !(allowed || fire);
    wasOpen = open;
  }
};

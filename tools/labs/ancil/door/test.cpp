// Test on your PC:   g++ test.cpp -o test   and   ./test        (online: onlinegdb.com, language C++, two files)
#include <stdio.h>
#include "door.h"
int good = 0, all = 0; void t(const char *n, bool ok) { all++; good += ok; printf("%s  %s\n", ok ? "ok   " : "wrong", n); }
uint32_t frame(uint8_t f, uint16_t c) { uint32_t d = (uint32_t)f << 16 | c; int a = 0, b = 0; for (int i = 12; i < 24; i++) a += d >> i & 1; for (int i = 0; i < 12; i++) b += d >> i & 1; return (uint32_t)(a & 1) << 25 | d << 1 | !(b & 1); }
struct Sim { Door d; uint32_t now = 1000; void run(uint32_t ms, bool open, bool fire = 0) { for (uint32_t e = now + ms; now < e; now += 100) d.update(now, 0, open, fire, 0); } void grant(bool open = 0) { d.update(now, 1, open, 0, 0); now += 100; } void reset(bool open = 0) { d.update(now, 0, open, 0, 1); now += 100; } };
int main() {
  uint8_t f; uint16_t c; bool w = true, p = true; for (uint32_t k = 0; k < 4000; k++) { uint8_t a = k * 37; uint16_t b = k * 7919; uint32_t r = frame(a, b); w &= wiegand(r, f, c) && f == a && c == b; p &= !wiegand(r ^ (1u << (k % 26)), f, c); }
  t("Wiegand: facility and card number", w); t("Wiegand: one wrong bit is found", p);
  { Sim s; s.run(1000, 0); t("the door is locked at the start", s.d.locked); s.grant(); s.run(4000, 0); t("4 s after the card: open", !s.d.locked); s.run(2000, 0); t("6 s after the card: locked again", s.d.locked && !s.d.forced); }
  { Sim s; s.run(500, 0); s.grant(); s.run(1000, 0); s.run(2000, 1); t("a person walks through: no alarm", !s.d.forced && !s.d.held); s.run(300, 0); t("the door closes and locks at once", s.d.locked); s.run(1000, 1); t("a second person without a card: alarm", s.d.forced); }
  { Sim s; s.run(500, 0); s.run(500, 1); t("the door opens without a card: forced", s.d.forced); s.run(3000, 0); t("the alarm stays when the door closes", s.d.forced); s.reset(); s.run(300, 0); t("the guard resets the alarm", !s.d.forced); }
  { Sim s; s.run(500, 0); s.grant(); s.run(500, 0); s.run(8000, 1); t("8 s open after a good card: no forced alarm", !s.d.forced && !s.d.held); s.run(23000, 1); t("31 s open: held alarm", s.d.held); s.run(300, 0); t("closed: the held alarm ends", !s.d.held && s.d.locked); }
  { Sim s; s.run(500, 0); s.run(2000, 0, 1); t("fire: unlocked", !s.d.locked); s.run(40000, 1, 1); t("fire and the door is open: no alarm", !s.d.forced && !s.d.held); s.run(500, 0, 1); s.run(500, 0, 0); t("after the fire: locked", s.d.locked); }
  { Sim s; s.now = 0xffffffff - 2000; s.d.update(s.now, 0, 0, 0, 0); s.now += 100; s.grant(); for (int i = 0; i < 30; i++) { s.d.update(s.now, 0, 0, 0, 0); s.now += 100; } t("the clock runs over after 49 days: still open after 3 s", !s.d.locked); for (int i = 0; i < 30; i++) { s.d.update(s.now, 0, 0, 0, 0); s.now += 100; } t("and locked after 6 s", s.d.locked); }
  if (good == all) printf("CODE 5371\n"); else printf("%d of %d are right\n", good, all);
}

/* A small program for the FPGA: a CRC-32 as a test, then a running light. leds.hex is made from it. */
#include <stdint.h>
#define LEDS (*(volatile uint32_t *)0x80000010)
static const char text[] = "123456789"; static volatile uint32_t sink;
#ifndef WAIT
#define WAIT 20000        /* about 0.05 s with 1.5 million instructions each second */
#endif
static void wait(int n) { for (int i = 0; i < n; i++) sink = i; }
int main(void) {
  uint32_t c = ~0u; for (const char *p = text; *p; p++) { c ^= (uint8_t)*p; for (int k = 0; k < 8; k++) c = c & 1 ? (c >> 1) ^ 0xEDB88320u : c >> 1; }
  if (~c != 0xCBF43926u) for (;;) { LEDS = 0x55; wait(WAIT * 4); LEDS = 0xAA; wait(WAIT * 4); }      /* every second LED: something is wrong */
  for (;;) { for (int i = 0; i < 7; i++) { LEDS = 1u << i; wait(WAIT); } for (int i = 7; i > 0; i--) { LEDS = 1u << i; wait(WAIT); } }
}

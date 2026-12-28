/* A picture and some text: the first program for your computer.
   The Mandelbrot set with whole numbers: 4096 means 1.0. RV32I has no multiplier, so GCC calls a function for each "*". */
#include "io.h"
int main(void) {
  say("Hello! This text comes from your own processor.\n"); uint32_t t0 = CLOCK;
  for (int step = 8; step; step >>= 1)                      /* first a rough picture, then finer ones */
    for (int y = 0; y < H; y += step) { LEDS = 1u << (y * 8 / H);
      for (int x = 0; x < W; x += step) {
        int cr = (x - 108) * 72, ci = (y - 60) * 72, r = 0, i = 0, n = 0;
        while (n < 48) { int r2 = (r * r) >> 12, i2 = (i * i) >> 12; if (r2 + i2 > 4 << 12) break; i = ((r * i) >> 11) + ci; r = r2 - i2 + cr; n++; }
        uint8_t c = n == 48 ? 0 : RGB(n * 22 > 255 ? 255 : n * 22, n * 9 > 255 ? 255 : n * 9, n < 12 ? 60 + n * 16 : 255 - n * 4);
        for (int b = 0; b < step && y + b < H; b++) for (int a = 0; a < step && x + a < W; a++) SCREEN[(y + b) * W + x + a] = c;
      }
      if ((y & 7) == 0) READY = 1;
    }
  say("Picture ready after "); number(CLOCK - t0); say(" instructions.\n"); READY = 1; LEDS = 255; for (;;) READY = 1;
}

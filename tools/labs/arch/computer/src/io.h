/* The hardware of the computer (see soc.v) */
#include <stdint.h>
#define W 160
#define H 120
#define SCREEN ((volatile uint8_t *)0x38000)
#define SCREEN4 ((volatile uint32_t *)0x38000)
#define TEXT   (*(volatile uint32_t *)0x80000000)
#define READY  (*(volatile uint32_t *)0x80000004)
#define KEYS   (*(volatile uint32_t *)0x80000008)   /* 1 up, 2 down, 4 left, 8 right, 16 space, 32 enter */
#define CLOCK  (*(volatile uint32_t *)0x8000000c)   /* instructions since the start */
#define LEDS   (*(volatile uint32_t *)0x80000010)
#define RGB(r, g, b) (uint8_t)(((r) & 0xe0) | (((g) & 0xe0) >> 3) | ((b) >> 6))
static inline void say(const char *s) { while (*s) TEXT = *s++; }
static inline void number(uint32_t n) { char b[12]; int i = 0; do { b[i++] = '0' + n % 10; n /= 10; } while (n); while (i) TEXT = b[--i]; }

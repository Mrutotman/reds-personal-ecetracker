/* Walk through a maze: arrows, or W A S D. Each column of the picture is one ray, as in the first 3D games.
   Fixed point numbers: 65536 means 1.0. No multiplier, no divider: GCC calls its own functions. */
#include "io.h"
#define N 16
static const char map[N][N + 1] = {
  "1111111111111111", "1000000100000001", "1022200100333001", "1020000000300001", "1020440111303331", "1000040000000001", "1110040222022201", "1000000200000201",
  "1033330204440201", "1030000200040001", "1030111200040331", "1000100000000301", "1410102220110301", "1000000020010001", "1044400000000001", "1111111111111111" };
static const int16_t quarter[65] = { 0,402,804,1205,1606,2006,2404,2801,3196,3590,3981,4370,4756,5139,5520,5897,6270,6639,7005,7366,7723,8076,8423,8765,9102,9434,9760,10080,10394,10702,11003,11297,11585,11866,12140,12406,12665,12916,13160,13395,13623,13842,14053,14256,14449,14635,14811,14978,15137,15286,15426,15557,15679,15791,15893,15986,16069,16143,16207,16261,16305,16340,16364,16379,16384 };
static int sine(int a) { a &= 255; int s = a < 128 ? 1 : -1; a &= 127; return 4 * s * quarter[a < 64 ? a : 128 - a]; }   /* 256 steps for one turn */
static uint8_t tex[4][32][32], shade[2][4][32][32], back[H];
static void paint(void) {
  for (int y = 0; y < 32; y++) for (int x = 0; x < 32; x++) { int noise = ((x * 37 + y * 91) ^ (x * y * 13)) & 31, row = y >> 3, bx = (x + (row & 1) * 8) & 15;
      int joint = (y & 7) == 0 || bx == 0; tex[0][y][x] = joint ? RGB(150, 140, 130) : RGB(190 + noise, 70 + noise, 50);                       /* bricks */
      int st = ((x >> 4) + (y >> 4)) & 1; tex[1][y][x] = ((x & 15) == 0 || (y & 15) == 0) ? RGB(60, 60, 70) : RGB(120 + st * 40 + noise, 125 + st * 40 + noise, 150);   /* stones */
      tex[2][y][x] = (x & 7) == 0 ? RGB(70, 40, 10) : RGB(170 + noise * 2, 110 + noise, 40);                                                   /* wood */
      int d = (x - 16) * (x - 16) + (y - 16) * (y - 16); tex[3][y][x] = d < 60 ? RGB(255, 224, 64) : d < 90 ? RGB(40, 60, 160) : RGB(50, 90 + noise * 2, 200); }   /* blue tiles with a sun */
  for (int t = 0; t < 4; t++) for (int y = 0; y < 32; y++) for (int x = 0; x < 32; x++) { uint8_t c = tex[t][y][x]; shade[0][t][x][y] = c; shade[1][t][x][y] = ((c >> 1) & 0x6d) + ((c >> 2) & 0x24); }
  for (int y = 0; y < H; y++) back[y] = y < H / 2 ? RGB(60 + y, 110 + y, 224) : RGB(40 + y / 2, 60 + y / 2, 40 + y / 3);
}
static int wall(int x, int y) { return map[(y >> 16) & 15][(x >> 16) & 15] - '0'; }
int main(void) {
  int px = 0x18000, py = 0x18000, a = 24; paint(); say("Arrows or W A S D: walk. Find the blue tiles.\n"); uint32_t last = CLOCK, pics = 0;
  for (;;) {
    uint32_t k = KEYS, now = CLOCK; int dx = sine(a + 64), dy = sine(a), v = (k & 1) ? 1 : (k & 2) ? -1 : 0; if (k & 4) a -= 3; if (k & 8) a += 3; if (k & 16) v *= 2;
    if (v) { int mx = v * (dx >> 4), my = v * (dy >> 4); if (!wall(px + mx * 4, py)) px += mx; if (!wall(px, py + my * 4)) py += my; }
    for (int c = 0; c < W; c++) {
      int cam = (c - W / 2) * 540, rx = dx - (int)(((int64_t)dy * cam) >> 16), ry = dy + (int)(((int64_t)dx * cam) >> 16), mx = px >> 16, my = py >> 16, side = 0, hit = 0;
      int ax = rx < 0 ? -rx : rx, ay = ry < 0 ? -ry : ry; if (ax < 256) ax = 256; if (ay < 256) ay = 256; uint32_t ddx = 0x7fffffffu / (uint32_t)ax * 2, ddy = 0x7fffffffu / (uint32_t)ay * 2;   /* 65536 = 1.0 */
      uint32_t fx = rx < 0 ? px & 0xffff : 0x10000 - (px & 0xffff), fy = ry < 0 ? py & 0xffff : 0x10000 - (py & 0xffff); uint32_t sx = (uint32_t)(((uint64_t)ddx * fx) >> 16), sy = (uint32_t)(((uint64_t)ddy * fy) >> 16);
      while (!hit) { if (sx < sy) { sx += ddx; mx += rx < 0 ? -1 : 1; side = 0; } else { sy += ddy; my += ry < 0 ? -1 : 1; side = 1; } hit = map[my & 15][mx & 15] - '0'; }
      uint32_t dist = side ? sy - ddy : sx - ddx; if (dist < 0x1800) dist = 0x1800; int h = (int)((118u << 16) / dist), w = side ? px + (int)(((int64_t)dist * rx) >> 16) : py + (int)(((int64_t)dist * ry) >> 16);
      const uint8_t *t = shade[side][hit - 1][(w >> 11) & 31]; int top = (H - h) / 2, y = 0; uint32_t step = (32u << 16) / (uint32_t)h, p = 0; volatile uint8_t *s = SCREEN + c;
      if (top < 0) { p = (uint32_t)(-top) * step; top = 0; } for (; y < top; y++, s += W) *s = back[y]; int end = H - top; for (; y < end; y++, s += W) { *s = t[(p >> 16) & 31]; p += step; } for (; y < H; y++, s += W) *s = back[y];
    }
    LEDS = 1u << ((a & 255) >> 5); READY = 1; if (++pics == 100) { say("Instructions for one picture: "); number((CLOCK - last) / 100); say("\n"); last = CLOCK; pics = 0; } (void)now;
  }
}

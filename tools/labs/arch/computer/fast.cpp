// Runs the computer with Verilator, as fast as possible. Keys come from the standard input, pictures go to the standard output.
#include "Vsoc.h"
#include "Vsoc___024root.h"
#include "verilated.h"
#include <atomic>
#include <chrono>
#include <cstdio>
#include <cstdint>
#include <cstring>
#include <thread>
#ifdef _WIN32
#include <fcntl.h>
#include <io.h>
#endif
static std::atomic<uint32_t> keys{0}; static std::atomic<long> limit{0}; static std::atomic<bool> stop{false};
static double now() { return std::chrono::duration<double>(std::chrono::steady_clock::now().time_since_epoch()).count(); }
int main(int argc, char **argv) {
#ifdef _WIN32
  _setmode(1, _O_BINARY);
#endif
  Vsoc *t = new Vsoc; auto &m = t->rootp->soc__DOT__m; for (int i = 0; i < 65536; i++) m[i] = 0;
  FILE *f = fopen(argv[1], "r"); if (!f) return 1; char w[64]; uint32_t a = 0; while (fscanf(f, "%60s", w) == 1) { if (w[0] == '@') a = strtoul(w + 1, 0, 16); else m[a++ & 65535] = strtoul(w, 0, 16); } fclose(f);
  std::thread([] { char k; long v; while (scanf(" %c%ld", &k, &v) == 2) { if (k == 'k') keys = v; else limit = v; } stop = true; }).detach();   // k5 = keys, h1000000 = instructions each second, 0 = no limit
  t->rst = 1; for (int i = 0; i < 4; i++) { t->clk = i & 1; t->eval(); } t->rst = 0;
  uint32_t kind[8] = {0}; uint64_t n = 0, n0 = 0; double t0 = now(), last = 0; char text[256]; int nt = 0;
  auto send = [&](bool pic) { double x = now(); uint32_t h[8] = {0x55aa1234u, (uint32_t)n, (uint32_t)(n >> 32), t->leds, pic ? 19200u : 0u, (uint32_t)nt, t->pc, t->ins}; fwrite(h, 4, 8, stdout); fwrite(kind, 4, 8, stdout); if (pic) fwrite((char *)&m[0x38000 / 4], 1, 19200, stdout); fwrite(text, 1, nt, stdout); fflush(stdout); nt = 0; memset(kind, 0, sizeof kind); last = x; };
  while (!stop) {
    long L0 = limit; int part = L0 > 0 && L0 < 1000000 ? (L0 / 50 > 1 ? L0 / 50 : 1) : 20000;
    for (int i = 0; i < part; i++) {
      uint32_t o = t->ins & 127; kind[o == 0x13 ? 0 : o == 0x33 ? 1 : o == 0x03 ? 2 : o == 0x23 ? 3 : o == 0x63 ? 4 : (o == 0x6f || o == 0x67) ? 5 : (o == 0x37 || o == 0x17) ? 6 : 7]++;
      t->keys = keys; t->clk = 0; t->eval(); t->clk = 1; t->eval(); n++;
      if (t->tx) { text[nt++] = t->ch; if (nt > 250) send(false); } if (t->frame) { if (now() - last > 0.028) send(true); }
    }
    double x = now(); if (x - last > (L0 > 0 && L0 < 1000 ? 0.05 : 0.2)) send(true); long L = limit; if (L > 0) { double due = t0 + double(n - n0) / L; if (due > x) std::this_thread::sleep_for(std::chrono::duration<double>(due - x < 1.0 ? due - x : 1.0)); if (due < x - 0.5) { t0 = x; n0 = n; } } else { t0 = x; n0 = n; }
  }
  return 0;
}

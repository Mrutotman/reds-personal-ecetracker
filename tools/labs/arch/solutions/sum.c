/* Lab 8: several threads count in one array.   gcc -O2 -pthread sum.c -o sum   and   ./sum
   Three versions: race (wrong result), lock (right, but slow), good (your work). */
#include <pthread.h>
#include <stdatomic.h>
#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#include <unistd.h>
#define N 40000000L
#define T 4
static unsigned char *data; static volatile long total; static pthread_mutex_t mu = PTHREAD_MUTEX_INITIALIZER;
static double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec + t.tv_nsec * 1e-9; }
static long from(long id) { return N / T * id; }

static void *race(void *p) { long id = (long)p; for (long i = from(id); i < from(id + 1); i++) if (data[i] > 99) total++; return 0; }
static void *lock(void *p) { long id = (long)p; for (long i = from(id); i < from(id + 1); i++) if (data[i] > 99) { pthread_mutex_lock(&mu); total++; pthread_mutex_unlock(&mu); } return 0; }
/* four counters in one cache line: right, but the cores fight for the line */
static struct { volatile long n; } near[T];
static void *neighbors(void *p) { long id = (long)p; for (long i = from(id); i < from(id + 1); i++) if (data[i] > 99) near[id].n++; return 0; }

/* ======= your work: right and fast. Count alone, and use the lock only once ======= */
static void *good(void *p) { long id = (long)p, n = 0; for (long i = from(id); i < from(id + 1); i++) if (data[i] > 99) n++; pthread_mutex_lock(&mu); total += n; pthread_mutex_unlock(&mu); return 0; }
/* ================================================================================== */

static double run(void *(*f)(void *), int threads) { pthread_t h[T]; total = 0; double t = now(); for (long i = 0; i < T; i++) { if (threads) pthread_create(&h[i], 0, f, (void *)i); else f((void *)i); } if (threads) for (int i = 0; i < T; i++) pthread_join(h[i], 0); return now() - t; }
int main(void) {
  data = malloc(N); unsigned x = 12345; long right = 0; for (long i = 0; i < N; i++) { x = x * 1103515245u + 12345u; data[i] = x >> 24; right += data[i] > 99; }
  printf("cores: %ld, right result: %ld\n", sysconf(_SC_NPROCESSORS_ONLN), right);
  double t1 = run(good, 0); long g1 = total; printf("good, one after the other  %7.3f s  %ld\n", t1, g1);
  double t = run(race, 1); printf("race, 4 threads            %7.3f s  %ld  lost: %ld\n", t, total, right - total);
  double tl = run(lock, 1); printf("lock, 4 threads            %7.3f s  %ld\n", tl, total);
  for (int i = 0; i < T; i++) near[i].n = 0;
  t = run(neighbors, 1); long s = 0; for (int i = 0; i < T; i++) s += near[i].n; printf("neighbors, 4 threads       %7.3f s  %ld\n", t, s);
  double tg = run(good, 1); long g = total; printf("good, 4 threads            %7.3f s  %ld\n", tg, g);
  if (g == right && g1 == right && tg < tl / 5) printf("CODE 3356\n"); else printf("not yet: the result must be right, and 5 times faster than the lock\n");
  return 0;
}

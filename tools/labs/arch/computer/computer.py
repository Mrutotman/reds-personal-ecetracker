"""Your processor as a real computer: memory, screen, keyboard, LEDs. It runs C programs.

  python3 computer/computer.py                 a picture and some text (hello)
  python3 computer/computer.py maze            a 3D game: arrows or W A S D
  python3 computer/computer.py my.c            your own C program (needs gcc-riscv64-unknown-elf)

Then open http://localhost:8393/. Your cpu.v and alu.v stand in the folder above. Save cpu.v, and the computer starts again with it.
With Verilator (Ubuntu or WSL: sudo apt install verilator g++ make) your processor does more than 10 million instructions each second.
Without it, Icarus Verilog is used: about 300 times slower. Good enough for hello, but too slow for the game."""
import http.server, json, os, shutil, struct, subprocess, sys, tempfile, threading, time, urllib.parse
HERE = os.path.dirname(os.path.abspath(__file__)); UP = os.path.dirname(HERE)
class Computer:
    def __init__(s, src, prog):
        s.src, s.prog, s.dir = src, prog, tempfile.mkdtemp(); s.p = None; s.lock = threading.Lock(); s.keys = s.limit = 0; s.clear(); s.busy, s.error, s.fast = True, "", bool(shutil.which("verilator") and shutil.which("make") and (shutil.which("g++") or shutil.which("clang++"))) and not os.environ.get("SLOW"); s.gen = 0
    def clear(s): s.pic, s.text, s.n, s.leds, s.kind, s.pc, s.ins, s.rate, s.seq = bytes(19200), "", 0, 0, [0] * 8, 0, 0, 0, 0
    def watch(s):
        seen = None
        while True:
            try: m = [os.path.getmtime(f) for f in s.src]
            except OSError: time.sleep(.5); continue
            if m != seen: seen = m; s.start()
            time.sleep(.5)
    def start(s):
        s.stop(); s.busy, s.error = True, ""; s.clear(); s.gen += 1; g = s.gen; print(time.strftime("%H:%M:%S"), "I build the computer with", "Verilator" if s.fast else "Icarus Verilog", flush=True)
        if s.fast: c = ["verilator", "--cc", "--exe", "--build", "-O3", "--x-assign", "fast", "--x-initial", "fast", "--noassert", "-Wno-fatal", "-Wno-lint", "-CFLAGS", "-O2", "--top-module", "soc", "-Mdir", os.path.join(s.dir, "obj"), "-o", "fast", os.path.join(HERE, "soc.v"), *s.src, os.path.join(HERE, "fast.cpp")]
        else: c = ["iverilog", "-g2005", "-o", os.path.join(s.dir, "slow"), os.path.join(HERE, "soc.v"), *s.src, os.path.join(HERE, "slow_tb.v")]
        try: r = subprocess.run(c, cwd=s.dir, capture_output=True, text=True, errors="replace")
        except OSError as e: s.error, s.busy = f"{c[0]} is not found. Install Icarus Verilog or Verilator. ({e})", False; print(s.error); return
        if r.returncode: s.error, s.busy = "Your Verilog has an error:\n" + "\n".join((r.stdout + r.stderr).splitlines()[:12]), False; print(s.error, flush=True); return
        shutil.copy(s.prog, os.path.join(s.dir, "p.hex")); s.busy = False; print(time.strftime("%H:%M:%S"), "It runs.", flush=True)
        if s.fast: s.p = subprocess.Popen([os.path.join(s.dir, "obj", "fast"), "p.hex"], cwd=s.dir, stdin=subprocess.PIPE, stdout=subprocess.PIPE); s.say(f"h{s.limit}"); threading.Thread(target=s.read, args=(s.p, g), daemon=True).start()
        else:
            open(os.path.join(s.dir, "out.txt"), "w").close(); s.p = subprocess.Popen(["vvp", "-n", "slow", "+f=p.hex"], cwd=s.dir, stdout=subprocess.DEVNULL); threading.Thread(target=s.follow, args=(s.p, g), daemon=True).start()
    def stop(s):
        if s.p: s.p.kill(); s.p.wait(); s.p = None
    def say(s, t):
        if s.fast and s.p:
            try: s.p.stdin.write((t + "\n").encode()); s.p.stdin.flush()
            except OSError: pass
    def news(s, n, leds, pc, ins, kind, pic, t): s.rate = .8 * s.rate + .2 * (n - s.n) / max(1e-6, t); s.n, s.leds, s.pc, s.ins, s.kind, s.pic = n, leds, pc, ins, [.7 * a + .3 * b for a, b in zip(s.kind, kind)], pic; s.seq += 1
    def read(s, p, g):
        f, t0 = p.stdout, time.time()
        while g == s.gen:
            h = f.read(64)
            if len(h) < 64: break
            h = struct.unpack("<16I", h); pic = f.read(h[4]) if h[4] else s.pic; s.text = (s.text + f.read(h[5]).decode("latin-1"))[-4000:]; t = time.time(); s.news(h[1] | h[2] << 32, h[3], h[6], h[7], h[8:], pic, t - t0); t0 = t
    def follow(s, p, g):
        f, t0, b = open(os.path.join(s.dir, "out.txt")), time.time(), ""
        while g == s.gen:
            b += f.read()
            if "\n" not in b: time.sleep(.1); continue
            l, b = b.split("\n", 1); q = l.split()
            if q[0] == "T": s.text += chr(int(q[1]))
            else: t = time.time(); s.news(*map(int, q[1:5]), list(map(int, q[5:13])), b"".join(bytes.fromhex(q[13][i:i + 8])[::-1] if "x" not in q[13][i:i + 8] else bytes(4) for i in range(0, 38400, 8)), t - t0); t0 = t
    def state(s): return dict(n=s.n, leds=s.leds, pc=s.pc, ins=s.ins, kind=[round(x) for x in s.kind], rate=round(s.rate), text=s.text, busy=s.busy, error=s.error, fast=s.fast, prog=os.path.basename(s.prog).rsplit(".", 1)[0], seq=s.seq, gen=s.gen)
TYPES = {".html": "text/html; charset=utf-8", ".js": "text/javascript; charset=utf-8", ".glb": "model/gltf-binary", ".webp": "image/webp", ".json": "application/json"}
def serve(c, port=8393):
    class H(http.server.BaseHTTPRequestHandler):
        protocol_version = "HTTP/1.1"
        def log_message(s, *a): pass
        def out(s, b, kind="application/json", code=200): b = b if isinstance(b, bytes) else json.dumps(b).encode(); s.send_response(code); s.send_header("Content-Type", kind); s.send_header("Content-Length", str(len(b))); s.send_header("Cache-Control", "no-store" if kind in ("application/json", "application/octet-stream") else "max-age=60"); s.end_headers(); s.wfile.write(b)
        def ok(s): return (s.headers.get("Host") or "").rsplit(":", 1)[0] in ("localhost", "127.0.0.1")
        def do_GET(s):
            if not s.ok(): return s.out({}, code=403)
            p = urllib.parse.unquote(urllib.parse.urlparse(s.path).path)
            if p == "/state": return s.out(c.state())
            if p == "/screen": return s.out(c.pic, "application/octet-stream")
            f = os.path.realpath(os.path.join(HERE, "index.html" if p == "/" else p.lstrip("/")))
            if not f.startswith(HERE + os.sep) or os.path.splitext(f)[1] not in TYPES or not os.path.isfile(f): return s.out({}, code=404)
            s.out(open(f, "rb").read(), TYPES[os.path.splitext(f)[1]])
        def do_POST(s):
            b = s.rfile.read(min(999, int(s.headers.get("Content-Length", 0))))
            if not s.ok() or s.headers.get("X-Computer") != "1": return s.out({}, code=403)
            b = json.loads(b or b"{}")
            if "keys" in b: c.keys = int(b["keys"]) & 63; c.say(f"k{c.keys}")
            if "limit" in b: c.limit = max(0, int(b["limit"])); c.say(f"h{c.limit}")
            if b.get("prog") in ("hello", "maze"): c.prog = os.path.join(HERE, b["prog"] + ".hex"); c.start()
            if b.get("reset"): c.start()
            s.out({})
    for q in range(port, port + 20):
        try: srv = http.server.ThreadingHTTPServer(("127.0.0.1", q), H); break
        except OSError: continue
    srv.daemon_threads = True; threading.Thread(target=srv.serve_forever, daemon=True).start(); return f"http://localhost:{q}/"
def compile_c(f):
    g = next((x for x in ("riscv64-unknown-elf-", "riscv32-unknown-elf-", "riscv-none-elf-") if shutil.which(x + "gcc")), None) or sys.exit("For your own C program, I need a RISC-V GCC: sudo apt install gcc-riscv64-unknown-elf")
    d = tempfile.mkdtemp(); S = os.path.join(HERE, "src"); e = os.path.join(d, "p.elf"); h = os.path.join(d, os.path.basename(f)[:-2] + ".hex")
    for c in ([g + "gcc", "-march=rv32i", "-mabi=ilp32", "-O2", "-ffreestanding", "-nostdlib", "-nostartfiles", "-I", S, "-T", os.path.join(S, "link.ld"), os.path.join(S, "start.s"), f, "-lgcc", "-o", e], [g + "objcopy", "-O", "verilog", "--verilog-data-width=4", e, h]):
        if subprocess.run(c).returncode: sys.exit("GCC found an error.")
    return h
def main():
    a = [x for x in sys.argv[1:]]; d = UP
    if "--cpu" in a: i = a.index("--cpu"); d = os.path.abspath(a[i + 1]); del a[i:i + 2]
    p = a[0] if a else "hello"; h = compile_c(os.path.abspath(p)) if p.endswith(".c") else p if os.path.isfile(p) else os.path.join(HERE, p + ".hex")
    if not os.path.isfile(h): sys.exit(__doc__)
    src = [os.path.join(d, f) for f in ("cpu.v", "alu.v")]
    for f in src:
        if not os.path.isfile(f): sys.exit("I cannot find " + f)
    c = Computer(src, os.path.abspath(h)); print(f"Your processor: {src[0]}\nOpen this page: {serve(c)}\nCtrl+C ends it.", flush=True); threading.Thread(target=c.watch, daemon=True).start()
    try:
        while True: time.sleep(1)
    except KeyboardInterrupt: c.stop(); print()
if __name__ == "__main__": main()

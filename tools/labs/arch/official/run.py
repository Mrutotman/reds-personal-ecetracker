"""The official tests of RISC-V International (riscv-tests, rv32ui) on your processor.

  python3 official/run.py          (your cpu.v and alu.v stand in the folder above)

Each test has 20 to 40 small cases for one instruction. The number of the first wrong case is shown:
look for "TEST_CASE( number" in the source, https://github.com/riscv-software-src/riscv-tests/tree/master/isa
Needs Python 3 and Icarus Verilog."""
import glob, os, shutil, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); UP = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.dirname(HERE)
if not shutil.which("iverilog"): sys.exit("Icarus Verilog (iverilog) is not found.")
src = [os.path.join(UP, f) for f in ("cpu.v", "alu.v")]
for f in src:
    if not os.path.isfile(f): sys.exit("I cannot find " + f)
d = tempfile.mkdtemp(); out = os.path.join(d, "t"); r = subprocess.run(["iverilog", "-g2005", "-o", out, *src, os.path.join(HERE, "tb.v")], capture_output=True, text=True)
if r.returncode: sys.exit(r.stderr)
good, T = 0, sorted(glob.glob(os.path.join(HERE, "*.hex")))
for f in T:
    n = os.path.basename(f)[:-4]; shutil.copy(f, os.path.join(d, "p.hex")); r = subprocess.run(["vvp", "-n", out, "+f=p.hex"], cwd=d, capture_output=True, text=True).stdout; l = next((x for x in r.splitlines() if x.startswith(("PASS", "FAIL"))), "FAIL no result"); good += l.startswith("PASS"); print(f"{n:8s}", l)
shutil.rmtree(d, True); print(f"\n{good} of {len(T)} official tests are right."); print("CODE 3940" if good == len(T) and good > 30 else "Not finished yet.")

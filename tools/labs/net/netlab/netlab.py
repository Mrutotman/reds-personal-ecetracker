#!/usr/bin/env python3
"""A live network on your computer (Ubuntu or WSL 2).

  sudo python3 netlab.py 3          starts the network of Lab 3 and its page in the browser
  sudo python3 netlab.py 3 check    tests your configuration and prints the CODE
The configurations are the files in the folder lab3. Change them with any text editor, then type  reload."""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)


def main():
    a = [x for x in sys.argv[1:] if not x.startswith("-")]; opt = [x for x in sys.argv[1:] if x.startswith("-")]
    if not a or not a[0].lstrip("lab").isdigit(): print(__doc__); return 1
    import engine, labs
    lab = a[0].lstrip("lab")
    if lab not in labs.NETS: print("Labs with a live network:", ", ".join(labs.NETS)); return 1
    if os.geteuid(): print("Please start with sudo: only root may build networks."); return 1
    if not os.path.exists("/usr/lib/frr/zebra"): print("FRRouting is missing. Type:  sudo apt install frr"); return 1
    folder = next((x[9:] for x in opt if x.startswith("--folder=")), os.path.join(HERE, "lab" + lab))
    def texts(): return {n: open(p, encoding="utf-8").read() for n in labs.NETS[lab]["devices"] if os.path.exists(p := os.path.join(folder, n + ".cfg"))}
    def start():
        t0 = time.time(); n = engine.Net(labs.NETS[lab], texts()); err = n.up()
        for d, line, text, e in err: print(f"  {d}.cfg, line {line}:  {text}\n      {e}")
        print(f"The network of Lab {lab} runs ({time.time() - t0:.1f} s)." + (f" {len(err)} line(s) with a mistake." if err else "")); n.err = err; return n
    def check(n):
        print(f"Lab {lab}: {labs.NETS[lab]['title']}"); T = labs.Report(); labs.CHECK[lab](n, T) if lab != "8" else labs.check8(n, T, folder); print(f"\nAll tests passed.  CODE {labs.CODE[lab]}" if T.ok else "\nNot finished. Read the first FAIL."); return T.ok
    n = start()
    if "check" in a:
        try: return 0 if check(n) else 1
        finally: n.down()
    import console, web
    box = dict(net=n, folder=folder, lab=lab)
    def reload(): box["net"].down(); box["net"] = start(); return box["net"].err
    box["reload"] = reload; box["check"] = check; url = web.serve(box)
    print(f"\nOpen this page in your browser:  {url}\n\nType  DEVICE COMMAND , for example:  R1 show ip route    PC1 ping 192.168.20.10\nAlso:  reload   check   cut R1 R2   join R1 R2   capture R1 R2 file.pcap   quit\n")
    try:
        while True:
            try: c = input("> ").strip()
            except EOFError: break
            w = c.split()
            if not w: continue
            n = box["net"]
            if w[0] in ("quit", "exit"): break
            elif w[0] == "reload": reload()
            elif w[0] == "check": check(n)
            elif w[0] in ("cut", "join") and len(w) == 3 and n.link(f"{w[1]}-{w[2]}") is None: print("There is no such cable.")
            elif w[0] in ("cut", "join") and len(w) == 3: n.cable(f"{w[1]} {w[2]}", w[0] == "join"); print("done")
            elif w[0] == "capture" and len(w) == 4 and (l := n.link(f"{w[1]} {w[2]}")): l.capture(w[3]); os.path.exists(w[3]) and os.chmod(w[3], 0o666); print(f"All frames on this cable go to {w[3]}. Open it in Wireshark (Ctrl+R shows the new ones).")
            else: print(console.run(n, w[0].rstrip("#>"), " ".join(w[1:])))
    except KeyboardInterrupt: pass
    finally: box["net"].down(); print("The network is gone.")
    return 0


if __name__ == "__main__": sys.exit(main())

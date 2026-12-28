"""The page in the browser: picture of the network, moving packets, and a console for each device. It listens only on this computer, and only with the key in the address."""
import http.server, json, os, secrets, threading, urllib.parse
import console, labs
HERE = os.path.dirname(os.path.abspath(__file__))


def serve(box, port=8377):
    key = secrets.token_urlsafe(9); lock = threading.Lock(); log = {"busy": False, "text": ""}
    def state(since):
        n = box["net"]; D = []
        for d in n.dev.values():
            t = n.topo["devices"][d.name]; a = {p: str(i["ip"]) for p, i in d.cfg.ifs.items() if i["ip"]} if d.kind == "router" else {"eth0": str((d.lease or {}).get("ip") or d.cfg["ip"] or "no address")} if d.kind == "pc" else {}
            D.append(dict(name=d.name, kind=d.kind, look=t.get("look", d.kind), x=t["x"], y=t["y"], ports={p.name: p.live() for p in d.ports.values() if p.link}, addr=a))
        ev = [e for e in list(n.events) if e["i"] > since]; keep = [e for e in ev if e["drop"]][-20:] + ev[-60:]; seen = set(); keep = [e for e in keep if not (e["i"] in seen or seen.add(e["i"]))]
        return dict(lab=box["lab"], title=n.topo["title"], run=n.started, dev=D, links=[dict(a=l.a.dev.name, pa=l.a.name, b=l.b.dev.name, pb=l.b.name, on=l.on, live=l.a.live() and l.b.live(), rate=l.rate) for l in n.links], events=[{k: e[k] for k in ("i", "l", "d", "p", "drop", "tag", "src", "dst", "n")} for e in keep], last=n.eid, errors=[list(e) for e in n.err], check=log)
    def check():
        log.update(busy=True, text=""); say = lambda t="": log.update(text=log["text"] + t + "\n")
        with lock:
            try:
                T = labs.Report(say); lab = box["lab"]; labs.check8(box["net"], T, box["folder"]) if lab == "8" else labs.CHECK[lab](box["net"], T); say(f"\nAll tests passed.  CODE {labs.CODE[lab]}" if T.ok else "\nNot finished. Read the first FAIL.")
            except Exception as e: say(f"The test stopped: {e!r}")
        log["busy"] = False
    class H(http.server.BaseHTTPRequestHandler):
        def log_message(s, *a): pass
        def out(s, b, kind="application/json", code=200):
            b = b if isinstance(b, bytes) else json.dumps(b).encode(); s.send_response(code); s.send_header("Content-Type", kind); s.send_header("Content-Length", str(len(b))); s.send_header("Cache-Control", "no-store"); s.end_headers(); s.wfile.write(b)
        def ok(s):
            q = dict(urllib.parse.parse_qsl(urllib.parse.urlparse(s.path).query)); host = (s.headers.get("Host") or "").rsplit(":", 1)[0]
            if q.get("key") != key or host not in ("localhost", "127.0.0.1"): s.out({"error": "Use the address from the terminal."}, code=403); return None
            return q
        def do_GET(s):
            q = s.ok()
            if q is None: return
            p = urllib.parse.urlparse(s.path).path
            if p == "/": return s.out(open(os.path.join(HERE, "web.html"), "rb").read(), "text/html; charset=utf-8")
            if p == "/state":
                try: return s.out(state(int(q.get("since", 0))))
                except Exception as e: return s.out({"error": str(e)}, code=503)
            s.out({}, code=404)
        def do_POST(s):
            if s.ok() is None: return
            b = json.loads(s.rfile.read(min(100000, int(s.headers.get("Content-Length", 0)))) or b"{}"); p = urllib.parse.urlparse(s.path).path; n = box["net"]
            if p == "/cmd":
                try: return s.out({"text": console.run(n, str(b["dev"]), str(b["cmd"])[:300])})
                except Exception as e: return s.out({"text": f"% {e}"})
            if p == "/cable": l = n.links[int(b["i"])]; n.cable(l.name, not l.on) if n.link(l.name) else None; return s.out({})
            if p == "/reload":
                with lock: return s.out({"errors": [list(e) for e in box["reload"]()]})
            if p == "/check":
                if not log["busy"]: threading.Thread(target=check, daemon=True).start()
                return s.out({})
            if p == "/config":
                name = str(b["dev"])
                if name not in n.dev: return s.out({}, code=404)
                f = os.path.join(box["folder"], name + ".cfg")
                if "text" in b:
                    new = not os.path.exists(f); open(f, "w", encoding="utf-8").write(str(b["text"]))
                    if new and os.environ.get("SUDO_UID"): os.chown(f, int(os.environ["SUDO_UID"]), int(os.environ.get("SUDO_GID", 0)))
                return s.out({"text": open(f, encoding="utf-8").read() if os.path.exists(f) else ""})
            s.out({}, code=404)
    for q in range(port, port + 20):
        try: srv = http.server.ThreadingHTTPServer(("127.0.0.1", q), H); break
        except OSError: continue
    srv.daemon_threads = True; threading.Thread(target=srv.serve_forever, daemon=True).start(); return f"http://localhost:{q}/?key={key}"

#!/usr/bin/env python3
"""A live plant for your PLC program. No extra packages needed.

  python3 plant.py 4 build     makes heater_live.st from your heater.st. Upload it to the OpenPLC Runtime, and start the PLC.
  python3 plant.py 4           starts the plant. It talks to the PLC with Modbus TCP, and shows the machine in the browser.
  python3 plant.py 4 check     tests your program on the running plant, and prints a second CODE.
Option:  --plc=ADDRESS:PORT    if the PLC does not run on this computer (standard: localhost:502)"""
import collections, http.server, json, math, os, random, re, socket, struct, sys, threading, time, urllib.parse
HERE = os.path.dirname(os.path.abspath(__file__)); UP = os.path.dirname(HERE)
R = random.Random()


class Plc:
    """Modbus TCP client: the cables between plant and PLC."""
    def __init__(s, host, port): s.addr, s.k, s.n, s.ok, s.next = (host, port), None, 0, False, 0
    def ask(s, pdu):
        s.n = (s.n + 1) % 65536; s.k.sendall(struct.pack(">HHHB", s.n, 0, len(pdu) + 1, 1) + pdu); h = b""
        while len(h) < 7: x = s.k.recv(7 - len(h)); h += x; assert x
        n = struct.unpack(">H", h[4:6])[0] - 1; b = b""
        while len(b) < n: x = s.k.recv(n - len(b)); b += x; assert x
        if b[0] & 128: raise OSError(f"Modbus error {b[1]}")
        return b
    def swap(s, words):
        """Sends the measured values to %MW0..., reads the outputs %QX1.0 to %QX1.7 and %QW10 to %QW15. None: no PLC."""
        if not s.k:
            if time.time() < s.next: return None
            try: s.k = socket.create_connection(s.addr, .4); s.k.settimeout(1); s.k.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
            except OSError: s.k = None; s.ok = False; s.next = time.time() + 1; return None
        try:
            w = [max(-32768, min(32767, int(round(x)))) for x in words]; s.ask(struct.pack(f">BHHB{len(w)}h", 16, 1024, len(w), 2 * len(w), *w)); b = s.ask(struct.pack(">BHH", 1, 8, 8))[2]; q = struct.unpack(">6h", s.ask(struct.pack(">BHH", 3, 10, 6))[2:14]); s.ok = True; return [bool(b >> i & 1) for i in range(8)], list(q)
        except (OSError, AssertionError, struct.error):
            try: s.k.close()
            except OSError: pass
            s.k, s.ok = None, False; return None


ma = lambda v, lo, hi: 4 + 16 * (v - lo) / (hi - lo)


class Plant:
    """Common parts: buttons, faults, trends. A plant has step(dt) and inputs()."""
    buttons, faults, sliders, trend = [], [], [], []
    def __init__(s): s.out, s.q, s.t, s.press, s.on, s.val = [False] * 8, [0] * 6, 0.0, {}, set(), {k: v for k, _, _, _, v, _ in s.sliders}; s.setup()
    def held(s, b): return s.press.get(b, 0) > time.monotonic()
    def push(s, b, secs=.6): s.press[b] = time.monotonic() + secs
    def noise(s, a): return R.gauss(0, a)


class Flow(Plant):
    title = "Orifice flow meter"; file = "scale.st"; blocks = "SCALE and FLOW"
    sliders = [("pump", "Speed of the pump", 0, 100, 60, "%")]; faults = [("wire", "Cut the wire of the Δp transmitter"), ("valve", "Close the valve")]; trend = [("q", "true flow", 0, 90, "m³/h"), ("plc", "flow in the PLC", 0, 90, "m³/h")]
    live = """
PROGRAM LIVE
  VAR
    DP_MA AT %MW0 : INT;                (* Δp transmitter, 0 to 25 kPa, in microampere *)
    LAMP AT %QX1.0 : BOOL;
    Q10 AT %QW10 : INT;                 (* flow, 0.01 m3/h *)
    T10 AT %QW11 : INT;                 (* total, 0.001 m3 *)
  END_VAR
  VAR
    S : SCALE;
    F : FLOW;
  END_VAR
  S(mA := INT_TO_REAL(DP_MA) / 1000.0, LO := 0.0, HI := 25.0);
  F(DP := S.PV, DP_MAX := 25.0, Q_MAX := 80.0, OK := NOT S.FAULT, TS := 0.1);
  LAMP := S.FAULT;
  Q10 := REAL_TO_INT(F.Q * 100.0);
  T10 := REAL_TO_INT(F.TOTAL * 1000.0) MOD 30000;
END_PROGRAM
"""
    def setup(s): s.flow = 0.0; s.total = 0.0; s.level = 40.0
    def step(s, dt):
        want = 0 if "valve" in s.on else max(0, s.val["pump"] / 100 * 88 - 6); s.flow += (want - s.flow) * dt / 1.4; s.true = max(0, s.flow + s.noise(.05)); s.total += s.true * dt / 3600; s.level = 45 + 25 * math.sin(s.t / 40); s.dp = 25 * (s.true / 80) ** 2; s.i = 0 if "wire" in s.on else ma(s.dp, 0, 25) + s.noise(.004)
    def inputs(s): return [s.i * 1000]
    def view(s): return dict(flow=s.true, dp=s.dp, i=s.i, level=s.level, total=s.total, q=s.true, plc=s.q[0] / 100, plctotal=s.q[1] / 1000, fault=s.out[0], valve="valve" not in s.on, pump=s.val["pump"])
    def show(s): return [("Flow in the PLC", f"{s.q[0]/100:.2f} m³/h"), ("Total in the PLC", f"{s.q[1]/1000:.3f} m³"), ("Reference meter", f"{s.true:.2f} m³/h"), ("Signal", f"{s.i:.2f} mA"), ("Fault", "signal fault" if s.out[0] else "none")]
    def check(s, T, wait):
        for p in (35, 65, 95):
            s.val["pump"] = p; wait(8); a = []
            for _ in range(10): a.append(s.q[0] / 100 - s.true); wait(.2)
            e = sum(a) / 10; T(f"pump at {p}%: the PLC shows the true flow", abs(e) < .02 * 80 and s.true > 5, f"{s.q[0]/100:.1f}, the reference meter shows {s.true:.1f} m³/h")
        a, b = s.q[1], s.total; wait(12); d = (s.q[1] - a) % 30000 / 1000; T("the total grows as in the reference meter", abs(d - (s.total - b)) < .04 * (s.total - b) + .002, f"{d*1000:.0f} L, reference {1000*(s.total-b):.0f} L")
        s.on.add("wire"); wait(1.5); q, t = s.q[0], s.q[1]; T("cut wire: the fault lamp is on", s.out[0]); wait(5); T("cut wire: the total stands still", s.q[1] == t, f"{s.q[1]-t} L more"); T("cut wire: the flow keeps the last good value", q > 500 and s.q[0] == q, f"{s.q[0]/100:.1f} m³/h"); s.on.discard("wire"); wait(2); T("wire repaired: the lamp is off, the total grows", not s.out[0] and s.q[1] != t)
        s.val["pump"] = 0; wait(12); T("pump off: the flow is exactly 0", s.q[0] == 0, f"{s.q[0]/100:.2f} m³/h"); s.val["pump"] = 60
    code = 7258


class Heater(Plant):
    title = "Hot water tank"; file = "heater.st"; blocks = "ONOFF"
    sliders = [("tap", "Hot water that people take", 0, 100, 10, "%")]; buttons = [("enable", "Heater switch", "switch")]; faults = []; trend = [("temp", "water", 20, 100, "°C"), ("el", "heater element", 20, 180, "°C")]
    live = """
PROGRAM LIVE
  VAR
    T_MA AT %MW0 : INT;                 (* temperature, 0 to 100 degrees C, in microampere *)
    SWITCH AT %MW1 : INT;
    CONTACTOR AT %QX1.0 : BOOL;
    SP10 AT %QW10 : INT;
  END_VAR
  VAR
    C : ONOFF;
  END_VAR
  C(PV := (INT_TO_REAL(T_MA) / 1000.0 - 4.0) / 16.0 * 100.0, SP := 80.0, HYS := 2.0, ENABLE := SWITCH = 1, MIN_OFF := T#10s);
  CONTACTOR := C.HEAT;
  SP10 := 800;
END_PROGRAM
"""
    def setup(s): s.w, s.e, s.on_, s.off, s.short, s.starts, s.rest = 62.0, 62.0, False, 99.0, 0, 0, []; s.on.add("enable")
    def step(s, dt):
        h = s.out[0]
        if h and not s.on_: s.starts += 1; s.rest.append(s.off)
        s.off = 0 if h else s.off + dt; s.on_ = h; s.e += dt * ((5.0 if h else 0) - .10 * (s.e - s.w)); s.w += dt * (.0125 * (s.e - s.w) - .0008 * (s.w - 28) - s.val["tap"] / 100 * .010 * (s.w - 28))
    def inputs(s): s.i = ma(s.w + s.noise(.06), 0, 100); return [s.i * 1000, int("enable" in s.on)]
    def view(s): return dict(temp=s.w, el=s.e, i=s.i, level=82, heat=s.out[0], tap=s.val["tap"])
    def show(s): return [("Water", f"{s.w:.1f} °C"), ("Set point", "80 ± 2 °C"), ("Contactor", "on" if s.out[0] else "off"), ("Heater element", f"{s.e:.0f} °C"), ("Starts", str(s.starts))]
    def check(s, T, wait):
        s.on.discard("enable"); wait(1); T("switch off: the contactor is off", not s.out[0]); s.on.add("enable"); s.val["tap"] = 10; wait(1)
        if s.w < 76: wait(3); T("cold water is heated", s.out[0], f"{s.w:.0f} °C")
        wait(120, lambda: s.w > 81.5); wait(25); lo, hi = [99], [0]; n = s.starts; s.rest.clear(); s.val["tap"] = 60
        def see(): lo[0] = min(lo[0], s.w); hi[0] = max(hi[0], s.w); return False
        wait(110, see); T("people take water: it stays between 75 and 86 °C", lo[0] > 75 and hi[0] < 86, f"{lo[0]:.1f} to {hi[0]:.1f} °C"); T("there is a band", hi[0] - lo[0] > 2.5, f"{hi[0]-lo[0]:.1f} °C"); T("the contactor rests 10 s before each start", bool(s.rest) and min(s.rest) > 9.5, f"shortest pause {min(s.rest):.1f} s" if s.rest else "it never started again"); T("few starts", 1 <= s.starts - n <= 8, f"{s.starts-n} in 110 s"); s.on.discard("enable"); wait(1); T("switch off: the contactor is off again", not s.out[0]); s.on.add("enable"); s.val["tap"] = 10
    code = 3917


class Pid(Plant):
    title = "Heat exchanger with a long pipe"; file = "pi.st"; blocks = "PI"
    sliders = [("sp", "Set point", 40, 70, 52, "°C"), ("load", "Cold water", 0, 100, 40, "%")]; faults = []; trend = [("sp", "set point", 30, 80, "°C"), ("temp", "temperature", 30, 80, "°C"), ("valve", "valve", 0, 100, "%")]
    live = """
PROGRAM LIVE
  VAR
    T_MA AT %MW0 : INT;                 (* temperature, 0 to 100 degrees C, in microampere *)
    SP10 AT %MW1 : INT;                 (* set point, 0.1 degrees C *)
    MANUAL AT %MW2 : INT;
    OUT10 AT %QW10 : INT;               (* steam valve, 0.1 % *)
  END_VAR
  VAR
    C : PI;
  END_VAR
  C(PV := (INT_TO_REAL(T_MA) / 1000.0 - 4.0) / 16.0 * 100.0, SP := INT_TO_REAL(SP10) / 10.0, TS := 0.1);
  OUT10 := REAL_TO_INT(C.OUT * 10.0);
END_PROGRAM
"""
    K, TAU, DEAD = 0.80, 24.0, 8.0
    def setup(s): s.x = 52.0; s.pipe = collections.deque([40.0] * 400); s.i = 12
    def step(s, dt):
        u = max(0, min(100, s.q[0] / 10)); s.pipe.append(u); n = int(s.DEAD / dt)
        while len(s.pipe) > n: d = s.pipe.popleft()
        s.x += dt / s.TAU * (20 + s.K * s.pipe[0] - .10 * (s.val["load"] - 40) - s.x); s.u = u
    def inputs(s): s.i = ma(s.x + s.noise(.05), 0, 100); return [s.i * 1000, s.val["sp"] * 10, 0]
    def view(s): return dict(temp=s.x, sp=s.val["sp"], valve=s.u, i=s.i, level=70, load=s.val["load"])
    def show(s): return [("Temperature", f"{s.x:.1f} °C"), ("Set point", f"{s.val['sp']:.0f} °C"), ("Steam valve", f"{s.u:.1f} %"), ("Dead time of the pipe", f"{s.DEAD:.0f} s")]
    def check(s, T, wait):
        s.val.update(sp=52, load=40); since = [time.monotonic()]
        def calm():
            if abs(s.x - 52) > .4: since[0] = time.monotonic()
            return time.monotonic() - since[0] > 25
        T("it comes to 52 °C, and stays there", wait(200, calm), f"{s.x:.1f} °C"); s.val["sp"] = 62; hi, last, t0 = [0], [0], time.monotonic()
        def see():
            hi[0] = max(hi[0], s.x)
            if abs(s.x - 62) > .5: last[0] = time.monotonic() - t0
            return False
        wait(110, see); T("step to 62 °C: overshoot below 15%", hi[0] < 63.5, f"highest {hi[0]:.1f} °C"); T("step to 62 °C: quiet after 75 s", last[0] < 75 and abs(s.x - 62) < .5, f"{last[0]:.0f} s"); s.val["load"] = 90; hi[0] = 0; lo = [99]; wait(90, lambda: lo.__setitem__(0, min(lo[0], s.x))); T("more cold water: back at 62 °C", abs(s.x - 62) < .5, f"lowest {lo[0]:.1f} °C, now {s.x:.1f} °C"); s.val.update(sp=52, load=40)
    code = 5634


class Conveyor(Plant):
    title = "Conveyor"; file = "conveyor.st"; blocks = "CONVEYOR"
    buttons = [("start", "START", "push"), ("stop", "STOP", "push"), ("reset", "Reset the motor protection", "push")]; faults = [("jam", "A box is stuck"), ("wire", "Cut the wire of the stop button")]; trend = [("speed", "speed", 0, 1, "m/s"), ("amps", "motor current", 0, 12, "A")]
    live = """
PROGRAM LIVE
  VAR
    B_START AT %MW0 : INT;
    B_STOP_OK AT %MW1 : INT;            (* 1 = not pressed *)
    THERMAL AT %MW2 : INT;              (* 1 = motor protection is good *)
    BEAM AT %MW3 : INT;                 (* 1 = a box is in the light barrier *)
    HORN AT %QX1.0 : BOOL;
    MOTOR AT %QX1.1 : BOOL;
    N AT %QW10 : INT;
  END_VAR
  VAR
    C : CONVEYOR;
  END_VAR
  C(START := B_START = 1, STOP_OK := B_STOP_OK = 1, THERMAL_OK := THERMAL = 1, PART := BEAM = 1);
  HORN := C.HORN;
  MOTOR := C.MOTOR;
  N := C.COUNT;
END_PROGRAM
"""
    LEN, BEAM = 6.0, 5.2
    def setup(s): s.v = 0.0; s.x = [.6, 2.1, 3.9]; s.hot = 0.0; s.trip = False; s.amps = 0; s.passed = 0; s.pos = 0.0; s.beam = False; s.gap = 1.3; s.log = []
    def step(s, dt):
        m = s.out[1] and not s.trip; jam = "jam" in s.on; s.v += ((.55 if m and not jam else 0) - s.v) * dt / .35; s.v = 0 if s.v < .003 else s.v; s.amps = (11 if jam else 4.2 + 3 * (1 - s.v / .55)) + s.noise(.05) if m else 0; s.hot = max(0, s.hot + dt * ((s.amps / 6) ** 2 - 1 if m else -.5)); s.pos += s.v * dt
        if s.hot > 9: s.trip = True
        if s.held("reset") and not jam: s.trip = False; s.hot = 0
        s.x = [x + s.v * dt for x in s.x if x < s.LEN + .3]
        if not s.x or min(s.x) > s.gap: s.x.append(-.3); s.gap = R.uniform(.9, 1.9)
        b = any(abs(x - s.BEAM) < .2 for x in s.x); s.passed += b and not s.beam; s.beam = b; s.stop_ok = not s.held("stop") and "wire" not in s.on; s.log.append((time.monotonic(), s.out[0], s.out[1])); del s.log[:-600]
    def inputs(s): return [s.held("start"), s.stop_ok, not s.trip, s.beam]
    def view(s): return dict(x=s.x, speed=s.v, pos=s.pos, amps=s.amps, horn=s.out[0], motor=s.out[1], beam=s.beam, trip=s.trip, count=s.q[0])
    def show(s): return [("Boxes", str(s.q[0])), ("Horn", "on" if s.out[0] else "off"), ("Motor", "on" if s.out[1] else "off"), ("Current", f"{s.amps:.1f} A"), ("Motor protection", "tripped" if s.trip else "good")]
    def check(s, T, wait):
        s.on.clear(); s.push("stop"); s.push("reset"); wait(1.5); T("at the start, nothing moves", not s.out[0] and not s.out[1]); s.push("start"); t0 = time.monotonic(); wait(1); T("START: first the horn, no motor", s.out[0] and not s.out[1]); wait(5, lambda: s.out[1]); d = time.monotonic() - t0; T("the motor starts after 3 s, and the horn ends", s.out[1] and 2.7 < d < 3.6 and not s.out[0], f"{d:.1f} s"); a = s.passed; wait(13); T("each box counts once", s.passed - a >= 3 and s.q[0] == s.passed - a, f"{s.q[0]} in the PLC, {s.passed-a} passed"); s.push("stop"); wait(1); T("STOP: the motor stops", not s.out[1]); wait(1); T("it does not start again by itself", not s.out[0] and not s.out[1])
        s.push("start", 20); wait(4.5); ran = s.out[1]; s.push("stop"); wait(5.5); T("a held START button does not start it again", ran and not s.out[1] and not s.out[0]); s.press.clear(); wait(.5); s.push("start"); wait(4.5); s.on.add("jam"); wait(9, lambda: s.trip); wait(.6); T("a stuck box: the protection trips, and the motor command goes away", s.trip and not s.out[1]); s.on.discard("jam"); s.push("reset"); wait(4.5); T("after the reset it waits for START", not s.out[1] and not s.out[0]); s.push("start"); wait(4.5); r = s.out[1]; s.on.add("wire"); wait(.8); T("a cut stop wire stops the motor", r and not s.out[1]); s.on.discard("wire")
    code = 8103


class Alarm(Plant):
    title = "Level alarm"; file = "alarm.st"; blocks = "HI_ALARM"
    sliders = [("in", "Water into the tank", 0, 100, 50, "%")]; buttons = [("ack", "ACK", "push"), ("splash", "Throw in a load (splash)", "push")]; faults = []; trend = [("level", "level", 60, 100, "%"), ("hi", "alarm limit", 60, 100, "%")]
    live = """
PROGRAM LIVE
  VAR
    L_MA AT %MW0 : INT;                 (* level, 0 to 100 %, in microampere *)
    B_ACK AT %MW1 : INT;
    A_ACTIVE AT %QX1.0 : BOOL;
    A_UNACK AT %QX1.1 : BOOL;
    N AT %QW10 : INT;
  END_VAR
  VAR
    A : HI_ALARM;
  END_VAR
  A(PV := (INT_TO_REAL(L_MA) / 1000.0 - 4.0) / 16.0 * 100.0, HI_SP := 90.0, BAND := 3.0, DELAY := T#2s, ACK := B_ACK = 1);
  A_ACTIVE := A.ACTIVE;
  A_UNACK := A.UNACK;
  N := A.COUNT;
END_PROGRAM
"""
    def setup(s): s.l = 78.0; s.wave = 0.0; s.phase = 0; s.pv = 78; s.cross = 0; s.over = False
    def step(s, dt):
        if s.held("splash"): s.wave = 14
        s.wave *= math.exp(-dt / .35); s.phase += dt; target = 60 + .64 * s.val["in"]; s.l += (target - s.l) * dt / 7; s.pv = s.l + 1.1 * math.sin(s.phase * 5) + .7 * math.sin(s.phase * 8.3) + s.noise(.25) + s.wave * abs(math.sin(s.phase * 9)); o = s.pv > 90; s.cross += o and not s.over; s.over = o
    def inputs(s): s.i = ma(s.pv, 0, 100); return [s.i * 1000, s.held("ack")]
    def view(s): return dict(level=s.pv, hi=90, i=s.i, wave=1.6 + s.wave, active=s.out[0], unack=s.out[1], count=s.q[0], inflow=s.val["in"])
    def show(s): return [("Level", f"{s.pv:.1f} %"), ("Alarm", "ACTIVE" if s.out[0] else "not active"), ("Confirmed", "no" if s.out[1] else "yes"), ("Alarms from your block", str(s.q[0])), ("Crossings of the limit", str(s.cross))]
    def check(s, T, wait):
        s.val["in"] = 30; s.push("ack"); wait(16); s.push("ack"); wait(1); n = s.q[0]; T("a normal level: no alarm", not s.out[0] and not s.out[1]); s.push("splash", .15); wait(5); T("a splash makes no alarm", s.q[0] == n and not s.out[0]); c = s.cross; s.val["in"] = 47; wait(30); T("near the limit: many crossings, but one alarm at most", s.q[0] - n <= 1 and s.cross - c >= 5, f"{s.cross-c} crossings, {s.q[0]-n} alarm(s)")
        s.val["in"] = 56; wait(14); T("a high level: active and not confirmed", s.out[0] and s.out[1] and s.q[0] - n == 1, f"{s.q[0]-n} alarm(s)"); s.push("ack"); wait(1.2); T("ACK: confirmed, but still active", s.out[0] and not s.out[1]); s.val["in"] = 30; wait(16); T("the level is normal again: the alarm ends", not s.out[0]); s.val["in"] = 58; wait(16); s.val["in"] = 30; wait(16); T("a second event ends without ACK: it stays unconfirmed", not s.out[0] and s.out[1] and s.q[0] - n == 2, f"{s.q[0]-n} alarms"); s.push("ack"); wait(1)
    code = 2486


class Batch(Plant):
    title = "Batch tank"; file = "batch.st"; blocks = "BATCH"
    buttons = [("start", "START", "push"), ("reset", "RESET", "push"), ("estop", "Emergency stop", "latch")]; faults = [("wire", "Cut the wire of the temperature transmitter"), ("stuck", "The fill valve is stuck")]; trend = [("level", "level", 0, 100, "%"), ("temp", "temperature", 20, 80, "°C")]
    live = """
PROGRAM LIVE
  VAR
    L_MA AT %MW0 : INT;
    T_MA AT %MW1 : INT;
    B_START AT %MW2 : INT;
    B_STOP_OK AT %MW3 : INT;
    B_RESET AT %MW4 : INT;
    V_FILL AT %QX1.0 : BOOL;
    V_DRAIN AT %QX1.1 : BOOL;
    HEATER AT %QX1.2 : BOOL;
    MIXER AT %QX1.3 : BOOL;
    ST AT %QW10 : INT;
    N AT %QW11 : INT;
  END_VAR
  VAR
    B : BATCH;
  END_VAR
  B(START := B_START = 1, STOP_OK := B_STOP_OK = 1, RESET := B_RESET = 1, LEVEL_MA := INT_TO_REAL(L_MA) / 1000.0, TEMP_MA := INT_TO_REAL(T_MA) / 1000.0);
  V_FILL := B.FILL;
  V_DRAIN := B.DRAIN;
  HEATER := B.HEAT;
  MIXER := B.MIX;
  ST := B.STATE;
  N := B.BATCHES;
END_PROGRAM
"""
    NAMES = {0: "idle", 1: "fill", 2: "heat", 3: "hold", 4: "drain", 9: "FAULT"}
    def setup(s): s.l, s.w, s.vf, s.vd, s.bad, s.top = 3.0, 28.0, 0.0, 0.0, 0, 0.0
    def step(s, dt):
        f, d, h, m = s.out[:4]; s.vf += ((f and "stuck" not in s.on) - s.vf) * dt / .5; s.vd += (d - s.vd) * dt / .5; s.l = max(0, min(100, s.l + dt * (2.4 * s.vf - 3.2 * s.vd * min(1, s.l / 4 + .15)))); s.w += dt * ((1.1 * 40 / max(25, s.l) * 1.6 if h else 0) - .004 * (s.w - 28) - (.05 * s.vf * (s.w - 28) if s.vf > .1 else 0)); s.bad += (f and d) or (h and not m) or (h and s.l < 29) or (s.q[0] in (0, 9) and any(s.out[:4])); s.top = max(s.top, s.l)
    def inputs(s): s.il = ma(s.l + s.noise(.08), 0, 100); s.it = 0 if "wire" in s.on else ma(s.w + s.noise(.05), 0, 100); return [s.il * 1000, s.it * 1000, s.held("start"), "estop" not in s.on, s.held("reset")]
    def view(s): return dict(level=s.l, temp=s.w, i=s.il, it=s.it, fill=s.vf, drain=s.vd, heat=s.out[2], mix=s.out[3], state=s.q[0], batches=s.q[1], estop="estop" in s.on)
    def show(s): return [("State", f"{s.q[0]}: {s.NAMES.get(s.q[0], '?')}"), ("Level", f"{s.l:.1f} %"), ("Temperature", f"{s.w:.1f} °C"), ("Outputs", ", ".join(n for n, o in zip(("fill", "drain", "heater", "mixer"), s.out) if o) or "all off"), ("Finished batches", str(s.q[1]))]
    def check(s, T, wait):
        st = lambda: s.q[0]; s.on.clear(); s.push("reset"); wait(1.5); T("idle, all outputs off", st() == 0 and not any(s.out[:4]), f"state {st()}")
        if st(): return
        s.l = min(s.l, 4); s.bad = 0; s.top = 0; n = s.q[1]; s.push("start"); wait(2); T("START: it fills", st() == 1 and s.out[0]); wait(90, lambda: st() == 2); T("at 80% it heats, with the mixer on", st() == 2 and 78 < s.l < 85 and s.out[2] and s.out[3], f"{s.l:.0f} %"); wait(120, lambda: st() == 3); t0 = time.monotonic(); hi, lo = [0], [99]; wait(40, lambda: (hi.__setitem__(0, max(hi[0], s.w)), lo.__setitem__(0, min(lo[0], s.w)), st() != 3)[2]); d = time.monotonic() - t0; T("it holds 60 °C for 20 s", 19 < d < 21.5 and lo[0] > 58 and hi[0] < 63.5, f"{d:.1f} s, {lo[0]:.1f} to {hi[0]:.1f} °C"); wait(60, lambda: st() == 0); T("it drains, and counts the batch", st() == 0 and s.l < 6 and s.q[1] == n + 1, f"level {s.l:.0f} %, batches {s.q[1]-n}")
        s.push("start"); wait(80, lambda: st() == 2); wait(2); s.on.add("wire"); wait(1); T("cut wire: fault, all off", st() == 9 and not any(s.out[:4])); s.push("reset"); wait(1.5); T("no reset while the wire is cut", st() == 9); s.on.discard("wire"); wait(1); T("the fault stays until RESET", st() == 9); s.push("reset"); wait(1.5); T("RESET: idle", st() == 0); s.l = 3; s.push("start"); wait(4); s.on.add("estop"); wait(.8); T("emergency stop: fault, all off", st() == 9 and not any(s.out[:4])); s.on.discard("estop"); s.push("reset"); wait(1.5); T("no forbidden output at any time, and never above 85%", s.bad == 0 and s.top < 85, f"{s.bad} times, highest level {s.top:.0f} %")
    code = 9371


PLANTS = {"3": Flow, "4": Heater, "5": Pid, "6": Conveyor, "7": Alarm, "9": Batch}


def build(lab, folder=UP):
    P = PLANTS[lab]; src = os.path.join(folder, P.file); t = open(src, encoding="utf-8").read(); i = t.find("(* ---------------- test program"); i = len(t) if i < 0 else i; new = re.sub(r"(\w+)\.st$", r"\1_live.st", src)
    open(new, "w", encoding="utf-8").write(t[:i].rstrip() + "\n\n(* ---------------- cables to the live plant: made by plant.py, do not change ---------------- *)" + P.live.rstrip().replace("Δ", "delta ") + "\n\nCONFIGURATION Config0\n  RESOURCE Res0 ON PLC\n    TASK Main(INTERVAL := T#100ms, PRIORITY := 0);\n    PROGRAM Inst0 WITH Main : LIVE;\n  END_RESOURCE\nEND_CONFIGURATION\n"); return new


class Run:
    DT = .05
    def __init__(s, lab, plc): s.lab, s.p, s.plc = lab, PLANTS[lab](), plc; s.hist = collections.deque(maxlen=1200); s.log = dict(busy=False, text=""); s.alive = True; threading.Thread(target=s.loop, daemon=True).start()
    def loop(s):
        n = 0; t = time.monotonic()
        while s.alive:
            k = max(1, min(20, int((time.monotonic() - t) / s.DT)))
            for _ in range(k): s.p.step(s.DT); s.p.t += s.DT          # the plant stays in real time, also when the network is slow
            t += k * s.DT; r = s.plc.swap(s.p.inputs())
            if r: s.p.out, s.p.q = r
            else: s.p.out = [False] * 8
            if n + k >= 5: n = 0; v = s.p.view(); s.hist.append([round(s.p.t, 2)] + [round(float(v[x]), 2) for x, *_ in s.p.trend])
            else: n += k
            d = t + s.DT - time.monotonic()
            if d > 0: time.sleep(d)
            elif d < -1: t = time.monotonic()
    def wait(s, secs, until=None):
        e = time.monotonic() + secs
        while time.monotonic() < e:
            if until and until(): return True
            time.sleep(.05)
        return False
    def check(s, say=print):
        ok = [True]
        def T(name, good, more=""): say(f"  {'PASS' if good else 'FAIL'}  {name}" + (f"   ({more})" if more else "")); ok[0] &= bool(good)
        say(f"Lab {s.lab}: {s.p.title}")
        if not s.wait(4, lambda: s.plc.ok): say(f"The PLC does not answer at {s.plc.addr[0]}:{s.plc.addr[1]}. Start it in the OpenPLC Runtime."); return False
        s.p.check(T, s.wait); say(f"\nAll tests passed.  CODE {s.p.code}" if ok[0] else "\nNot finished. Read the first FAIL."); return ok[0]


def serve(run, port=8390):
    TYPES = {".html": "text/html; charset=utf-8", ".js": "text/javascript", ".glb": "model/gltf-binary", ".png": "image/png"}
    class H(http.server.BaseHTTPRequestHandler):
        def log_message(s, *a): pass
        def out(s, b, kind="application/json", code=200): b = b if isinstance(b, bytes) else json.dumps(b).encode(); s.send_response(code); s.send_header("Content-Type", kind); s.send_header("Content-Length", str(len(b))); s.end_headers(); s.wfile.write(b)
        def local(s): return (s.headers.get("Host") or "").rsplit(":", 1)[0] in ("localhost", "127.0.0.1")
        def do_GET(s):
            if not s.local(): return s.out({}, code=403)
            u = urllib.parse.urlparse(s.path); p = u.path; P = run.p
            if p == "/state":
                q = float(dict(urllib.parse.parse_qsl(u.query)).get("t", 0)); return s.out(dict(lab=run.lab, title=P.title, plc=run.plc.ok, t=P.t, v=P.view(), show=P.show(), on=sorted(P.on), press=[b for b in P.press if P.held(b)], val=P.val, hist=[h for h in list(run.hist) if h[0] > q], check=run.log))
            if p == "/info": return s.out(dict(lab=run.lab, title=P.title, buttons=P.buttons, faults=P.faults, sliders=P.sliders, trend=P.trend, file=P.file))
            f = os.path.realpath(os.path.join(HERE, "index.html" if p == "/" else p.lstrip("/")))
            if not f.startswith(HERE + os.sep) or os.path.splitext(f)[1] not in TYPES or not os.path.isfile(f): return s.out({}, code=404)
            s.out(open(f, "rb").read(), TYPES[os.path.splitext(f)[1]])
        def do_POST(s):
            if not s.local() or s.headers.get("X-Plant") != "1": return s.out({}, code=403)
            b = json.loads(s.rfile.read(min(9999, int(s.headers.get("Content-Length", 0)))) or b"{}"); P = run.p; k = str(b.get("k"))
            if b["do"] == "push" and k in [x[0] for x in P.buttons]: P.push(k)
            elif b["do"] == "toggle" and k in [x[0] for x in P.buttons + P.faults]: P.on ^= {k}
            elif b["do"] == "set" and k in P.val: P.val[k] = float(b["v"])
            elif b["do"] == "check" and not run.log["busy"]:
                def go():
                    run.log.update(busy=True, text="")
                    try: run.check(lambda t: run.log.update(text=run.log["text"] + t + "\n"))
                    except Exception as e: run.log["text"] += f"The test stopped: {e!r}\n"
                    run.log["busy"] = False
                threading.Thread(target=go, daemon=True).start()
            s.out({})
    for q in range(port, port + 20):
        try: srv = http.server.ThreadingHTTPServer(("127.0.0.1", q), H); break
        except OSError: continue
    srv.daemon_threads = True; threading.Thread(target=srv.serve_forever, daemon=True).start(); return f"http://localhost:{q}/"


def main():
    a = [x for x in sys.argv[1:] if not x.startswith("-")]; o = dict(x[2:].split("=", 1) for x in sys.argv[1:] if x.startswith("--") and "=" in x)
    if not a or a[0] not in PLANTS: print(__doc__); print("\nLabs with a live plant:", ", ".join(PLANTS)); return 1
    if "build" in a: f = build(a[0], o.get("folder", UP)); print(f"{f} is ready. In the OpenPLC Runtime: Programs, upload this file, then Start PLC."); return 0
    h, _, p = o.get("plc", "localhost:502").partition(":"); run = Run(a[0], Plc(h, int(p or 502)))
    if "check" in a: return 0 if run.check() else 1
    print(f"Lab {a[0]}: {run.p.title}\nOpen this page in your browser:  {serve(run)}\nEnd with Ctrl+C.")
    try:
        while True: time.sleep(1)
    except KeyboardInterrupt: print()
    return 0


if __name__ == "__main__": sys.exit(main())

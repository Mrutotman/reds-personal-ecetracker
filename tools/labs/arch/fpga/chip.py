"""Draws the chip after placement: which part of your design sits where.  python3 chip.py   makes chip.svg from placed.json"""
import collections, json, os, re
H = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(os.path.join(H, "placed.json"))); m = next(v for k, v in D["modules"].items() if v.get("cells")); C = collections.defaultdict(collections.Counter)
KIND = [("registers x0 to x31", r"^u\.x(\[|_|\b)", "#2c7fb8"), ("reading the registers", r"^(u\.a|u\.b|wdata)(\[|_|\b)", "#41b6c4"), ("ALU and result", r"^(u\.wb|u\.y|u\.u|addr|a)(\[|_|\b|\.)", "#e6550d"), ("next PC", r"^u\.(next|pc|imm)", "#31a354"), ("memory, clock, other", r"", "#756bb1")]
def kind(n): return next(i for i, k in enumerate(KIND) if re.search(k[1], n))
N = collections.Counter()
for n, c in m["cells"].items():
    b = c.get("attributes", {}).get("NEXTPNR_BEL", ""); q = re.match(r"X(\d+)/Y(\d+)/(\w+)", b)
    if q: k = kind(n) if c["type"] == "ICESTORM_LC" else 4; C[int(q[1]), int(q[2])][k] += 1; N[k] += c["type"] == "ICESTORM_LC"
S = 22; W, L = 34 * S, 34 * S; o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W + 20} {L + 70}" font-family="system-ui,sans-serif"><rect width="100%" height="100%" fill="#fff"/><g transform="translate(10 10)"><rect width="{W}" height="{L}" rx="8" fill="#15202b"/>']
for x in range(34):
    for y in range(34):
        c = C.get((x, y)); n = sum(c.values()) if c else 0; f = KIND[c.most_common(1)[0][0]][2] if n else "#22303d"; o.append(f'<rect x="{x * S + 1}" y="{(33 - y) * S + 1}" width="{S - 2}" height="{S - 2}" rx="2" fill="{f}" opacity="{.35 + .65 * min(1, n / 8) if n else 1:.2f}"/>')
o.append("</g>" + "".join(f'<rect x="{12 + (i % 3) * 250}" y="{L + 22 + 24 * (i // 3)}" width="16" height="16" rx="3" fill="{k[2]}"/><text x="{34 + (i % 3) * 250}" y="{L + 35 + 24 * (i // 3)}" font-size="14" fill="#223">{k[0]}: {N[i]}</text>' for i, k in enumerate(KIND)) + "</svg>")
open(os.path.join(H, "chip.svg"), "w").write("\n".join(o)); print("chip.svg shows the chip. Logic cells:", ", ".join(f"{k[0]} {N[i]}" for i, k in enumerate(KIND)))

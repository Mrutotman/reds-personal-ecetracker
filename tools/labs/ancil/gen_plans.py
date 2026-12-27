import sys, math, ezdxf; sys.dont_write_bytecode = True
from check import P
LY = dict(WALLS=7, DOORS=8, TEXT=3, FIRE=1, SOUND=5, CCTV=6, DATA=4, LEGEND=8)
OF = dict(SMOKE="FIRE", HEAT="FIRE", PULL="FIRE", HORN="FIRE", CAMERA="CCTV", SPEAKER="SOUND", OUTLET="DATA", RACK="DATA")
DO = {"school": [("101", 7, 11), ("102", 11, 11), ("Lab", 20, 11), ("Lab", 33, 11), ("Office", 10, 8), ("Kitchen", 16, 8), ("Canteen", 22, 8), ("Canteen", 34, 8)], "clinic": [("", 4, 10), ("", 18, 10), ("", 27, 10), ("", 35, 10), ("", 43, 10), ("", 4, 13), ("", 12, 13), ("", 20, 13), ("", 30, 13), ("", 42, 13)]}
def plan(name, path, dev=()):
    b = P[name]; d = ezdxf.new("R2000", setup=False); d.header["$INSUNITS"] = 6; m = d.modelspace()
    for k, c in LY.items(): d.layers.add(k, color=c)
    def blk(n, f): B = d.blocks.new(n); f(B)
    T = lambda B, t, h=.35, x=0, y=0: B.add_text(t, height=h, dxfattribs=dict(layer="0")).set_placement((x, y), align=ezdxf.enums.TextEntityAlignment.MIDDLE_CENTER)
    A = dict(layer="0")
    blk("SMOKE", lambda B: (B.add_circle((0, 0), .35, A), T(B, "S"))); blk("HEAT", lambda B: (B.add_circle((0, 0), .35, A), T(B, "H")))
    blk("PULL", lambda B: (B.add_lwpolyline([(-.25, -.25), (.25, -.25), (.25, .25), (-.25, .25)], close=True, dxfattribs=A), T(B, "P", .3))); blk("HORN", lambda B: (B.add_lwpolyline([(-.3, -.3), (.3, -.3), (0, .3)], close=True, dxfattribs=A), T(B, "F", .22, 0, -.1)))
    c, s = math.cos(math.radians(42)), math.sin(math.radians(42)); blk("CAMERA", lambda B: (B.add_lwpolyline([(-.4, -.2), (0, -.2), (0, .2), (-.4, .2)], close=True, dxfattribs=A), B.add_line((0, 0), (3 * c, 3 * s), A), B.add_line((0, 0), (3 * c, -3 * s), A), B.add_line((0, 0), (1, 0), A)))
    blk("SPEAKER", lambda B: (B.add_circle((0, 0), .3, A), B.add_circle((0, 0), .12, A))); blk("OUTLET", lambda B: (B.add_lwpolyline([(-.2, -.15), (.2, -.15), (0, .2)], close=True, dxfattribs=A),)); blk("RACK", lambda B: (B.add_lwpolyline([(-.3, -.4), (.3, -.4), (.3, .4), (-.3, .4)], close=True, dxfattribs=A), B.add_line((-.3, -.4), (.3, .4), A)))
    seen = set()
    for r in b["rooms"]:
        x, y, w, h = r[2:]
        for q in (((x, y), (x + w, y)), ((x + w, y), (x + w, y + h)), ((x, y + h), (x + w, y + h)), ((x, y), (x, y + h))):
            if q not in seen: seen.add(q); m.add_line(*q, dxfattribs=dict(layer="WALLS"))
        m.add_text(r[0], height=.5, dxfattribs=dict(layer="TEXT")).set_placement((x + w / 2, y + .8), align=ezdxf.enums.TextEntityAlignment.MIDDLE_CENTER)
    for _, x, y in DO[name]: m.add_line((x - .5, y), (x + .5, y), dxfattribs=dict(layer="DOORS")); m.add_arc((x - .5, y), 1, 0, 90, dxfattribs=dict(layer="DOORS")) if y in (11, 13) else m.add_arc((x - .5, y), 1, 270, 360, dxfattribs=dict(layer="DOORS"))
    W = max(r[2] + r[4] for r in b["rooms"]); H = max(r[3] + r[5] for r in b["rooms"])
    for x, y in b["exits"]: m.add_line((x, y - .9), (x, y + .9), dxfattribs=dict(layer="DOORS")); m.add_text("EXIT", height=.4, dxfattribs=dict(layer="TEXT")).set_placement((x + (-1.2 if x == 0 else 1.2), y), align=ezdxf.enums.TextEntityAlignment.MIDDLE_CENTER)
    for i, (n, t) in enumerate((("SMOKE", "smoke detector"), ("HEAT", "heat detector"), ("PULL", "manual pull station"), ("HORN", "horn and flash"), ("CAMERA", "camera 4 MP, 84 degrees"), ("SPEAKER", "ceiling speaker"), ("OUTLET", "double data socket"), ("RACK", "data rack"))): y = H - 1 - 2 * i; m.add_blockref(n, (W + 5, y), dict(layer=OF[n])); m.add_text(n + "  " + t, height=.4, dxfattribs=dict(layer="LEGEND")).set_placement((W + 9, y), align=ezdxf.enums.TextEntityAlignment.MIDDLE_LEFT)
    for n, x, y, *a in dev: m.add_blockref(n, (x, y), dict(layer=OF[n], rotation=a[0] if a else 0))
    d.set_modelspace_vport(H + 8, center=(W / 2 + 12, H / 2)); d.saveas(path)
def auto(name, rack):
    b = P[name]; D = []
    from check import boxes
    def sp(n, r, S): nx, ny = math.ceil(r[4] / S - 1e-9), math.ceil(r[5] / S - 1e-9); D.extend((n, r[2] + r[4] * (i + .5) / nx, r[3] + r[5] * (j + .5) / ny) for i in range(nx) for j in range(ny))
    for r in b["rooms"]:
        k = r[1] == "kitchen"; sp("HEAT" if k else "SMOKE", r, 6 if k else 9.1); sp("SPEAKER", r, 5); D.append(("HORN", r[2] + .5, r[3] + r[5] / 2 + .6))
        if r[1] in ("office", "lab"): c = math.ceil(r[4] * r[5] / 10 - 1e-9); D.extend(("OUTLET", r[2] + r[4] * (i + .5) / math.ceil(c / 2), r[3] + (.3 if i2 else r[5] - .3)) for i in range(math.ceil(c / 2)) for i2 in (0, 1))
    for x, y in b["exits"]: e = 1 if x == 0 else -1; D += [("PULL", x + .6 * e, y + 1.2), ("CAMERA", x + 5 * e, y + 1, 191 if e > 0 else -11)]
    return D + [("RACK", *rack)]
plan("school", "school.dxf"); plan("clinic", "clinic.dxf"); plan("school", "solutions/school.dxf", auto("school", (17.5, 11.6))); plan("clinic", "solutions/clinic.dxf", auto("clinic", (25, 13.6)))

"""Circuit figures for Circuits 2 (schemdraw -> SVG in content/circuits2/fig/). Letter subscripts are written plainly (Vs, RL)."""
import schemdraw
import schemdraw.elements as e
from pathlib import Path

schemdraw.use("svg")
OUT = Path(__file__).resolve().parents[2] / "content" / "circuits2" / "fig"


def save(d, name):
    OUT.mkdir(parents=True, exist_ok=True)
    d.save(str(OUT / f"{name}.svg"), transparent=False)


def fig_series():
    with schemdraw.Drawing(show=False) as d:
        d.config(fontsize=13, unit=2.4)
        d += (V := e.SourceSin().up().label("Vs"))
        d += e.Resistor().right().label("R")
        d += e.Inductor().right().label("L")
        d += e.Capacitor().down().label("C", loc="bot")
        d += e.Line().left().tox(V.start)
    save(d, "series_rlc")


def fig_parallel():
    with schemdraw.Drawing(show=False) as d:
        d.config(fontsize=13, unit=2.4)
        d += (V := e.SourceSin().up().label("Vs"))
        d += e.Line().right()
        d.push(); d += e.Resistor().down().label("R", loc="bot"); d.pop()
        d += e.Line().right()
        d.push(); d += e.Inductor().down().label("L", loc="bot"); d.pop()
        d += e.Line().right()
        d += e.Capacitor().down().label("C", loc="bot")
        d += e.Line().left().tox(V.start)
    save(d, "parallel_rlc")


def fig_mesh():
    with schemdraw.Drawing(show=False) as d:
        d.config(fontsize=12, unit=2.6)
        d += (V1 := e.SourceSin().up().label("$V_1$"))
        d += e.Resistor().right().label("$Z_1$")
        d.push(); d += e.Resistor().down().label("$Z_3$", loc="bot"); d += e.Line().left().tox(V1.start); d.pop()
        d += e.Resistor().right().label("$Z_2$")
        d += e.SourceSin().down().reverse().label("$V_2$", loc="bot")
        d += e.Line().left().length(d.unit)
        d += e.Label().at((1.2, 0.45)).label("$I_1$ (cw)", fontsize=11)
        d += e.Label().at((4.1, 0.45)).label("$I_2$ (cw)", fontsize=11)
    save(d, "ac_mesh")


def fig_thev():
    with schemdraw.Drawing(show=False) as d:
        d.config(fontsize=12, unit=2.6)
        d += (V := e.SourceSin().up().label("Vs"))
        d += e.Resistor().right().label("$Z_1$")
        d.push(); d += e.Resistor().down().label("$Z_2$", loc="bot"); d += e.Line().left().tox(V.start); d.pop()
        d += e.Line().right().length(1.4)
        d += e.Dot(open=True).label("a", loc="right")
        d += e.Gap().down().label(["", "ZL", ""])
        d += e.Dot(open=True).label("b", loc="right")
        d += e.Line().left().length(1.4)
    save(d, "ac_thev")


def fig_xfmr():
    with schemdraw.Drawing(show=False) as d:
        d.config(fontsize=12, unit=2.4)
        d += (V := e.SourceSin().up().label("Vs"))
        d += e.Line().right().length(1.2)
        d += (T := e.Transformer(t1=4, t2=4).right().anchor("p1").label("N1 : N2", loc="top", ofst=0.6))
        d += e.Line().at(T.s1).right().length(1.2)
        d += e.Resistor().down().toy(T.s2).label("ZL", loc="bot")
        d += e.Line().left().to(T.s2)
        d += e.Line().at(T.p2).left().length(1.2)
        d += e.Line().up().to(V.start) if False else e.Line().to(V.start)
    save(d, "xfmr")


def fig_wye():
    with schemdraw.Drawing(show=False) as d:
        d.config(fontsize=12, unit=2.0)
        d += (n := e.Dot().label("n", loc="bot"))
        d += e.Resistor().at(n.center).up().label("Zy", loc="bot")
        d += e.Line().up().length(0.6); d += e.Dot().label("a", loc="top")
        d += e.Resistor().at(n.center).theta(-30).label("Zy")
        d += e.Dot().label("b", loc="right")
        d += e.Resistor().at(n.center).theta(210).label("Zy", loc="bot")
        d += e.Dot().label("c", loc="left")
    save(d, "wye")


def fig_lowpass():
    with schemdraw.Drawing(show=False) as d:
        d.config(fontsize=13, unit=2.6)
        d += e.Dot(open=True).label("vin", loc="left")
        d += e.Resistor().right().label("R")
        d += e.Dot()
        d.push(); d += e.Capacitor().down().label("C", loc="bot"); d += e.Line().left(); d += e.Dot(open=True); d.pop()
        d += e.Line().right().length(1.2); d += e.Dot(open=True).label("vout", loc="right")
    save(d, "lowpass")


def fig_twoport():
    with schemdraw.Drawing(show=False) as d:
        d.config(fontsize=12, unit=2.0)
        d += e.Dot(open=True).at((0, 0)).label("+", loc="left")
        d += e.Line().right().length(1.6).label("I1 →", loc="top")
        d += e.Line().at((0, -2.4)).right().length(1.6)
        d += e.Dot(open=True).at((0, -2.4)).label("−", loc="left")
        d += e.Label().at((-0.9, -1.2)).label("V1")
        for a, b in [((1.6, 0.6), (4.8, 0.6)), ((4.8, 0.6), (4.8, -3.0)), ((4.8, -3.0), (1.6, -3.0)), ((1.6, -3.0), (1.6, 0.6))]:
            d += e.Line().at(a).to(b)
        d += e.Label().at((3.2, -0.9)).label("two-port")
        d += e.Label().at((3.2, -1.6)).label("network", fontsize=11)
        d += e.Line().at((4.8, 0)).right().length(1.6).label("← I2", loc="top")
        d += e.Dot(open=True).label("+", loc="right")
        d += e.Line().at((4.8, -2.4)).right().length(1.6)
        d += e.Dot(open=True).label("−", loc="right")
        d += e.Label().at((7.3, -1.2)).label("V2")
    save(d, "twoport")


def fig_tnet():
    with schemdraw.Drawing(show=False) as d:
        d.config(fontsize=12, unit=2.2)
        d += e.Dot(open=True).label("1", loc="left")
        d += e.Resistor().right().label("Za")
        d += (m := e.Dot())
        d += e.Resistor().right().label("Zb")
        d += e.Dot(open=True).label("2", loc="right")
        d += e.Resistor().at(m.center).down().label("Zc", loc="bot")
        d += (g := e.Dot())
        d += e.Line().at(g.center).left().length(2.2); d += e.Dot(open=True).label("1′", loc="left")
        d += e.Line().at(g.center).right().length(2.2); d += e.Dot(open=True).label("2′", loc="right")
    save(d, "tnet")


def fig_pinet():
    with schemdraw.Drawing(show=False) as d:
        d.config(fontsize=12, unit=2.2)
        d += e.Dot(open=True).label("1", loc="left")
        d += e.Line().right().length(1.2)
        d += (a := e.Dot())
        d += e.Resistor().right().label("Z2")
        d += (b := e.Dot())
        d += e.Line().right().length(1.2)
        d += e.Dot(open=True).label("2", loc="right")
        d += e.Resistor().at(a.center).down().label("Z1", loc="bot")
        d += (ga := e.Dot())
        d += e.Resistor().at(b.center).down().label("Z3", loc="bot")
        d += (gb := e.Dot())
        d += e.Line().at(ga.center).left().length(1.2); d += e.Dot(open=True).label("1′", loc="left")
        d += e.Line().at(ga.center).to(gb.center)
        d += e.Line().at(gb.center).right().length(1.2); d += e.Dot(open=True).label("2′", loc="right")
    save(d, "pinet")


def fig_coupled():
    with schemdraw.Drawing(show=False) as d:
        d.config(fontsize=12, unit=2.2)
        d += (V := e.SourceSin().up().label("V1"))
        d += e.Line().right().length(1.4).label("I1 →", loc="top")
        d += (L1 := e.Inductor2(loops=3).down().label("L1", loc="bot"))
        d += e.Line().left().tox(V.start)
        d += e.Label().at((L1.start[0] + 0.35, L1.start[1] - 0.35)).label("●", fontsize=10)
        d += e.Label().at((L1.start[0] + 1.25, L1.start[1] - 0.35)).label("●", fontsize=10)
        d += (L2 := e.Inductor2(loops=3).at((L1.start[0] + 1.6, L1.start[1])).down().flip().label("L2", loc="bot"))
        d += e.Label().at((L1.start[0] + 0.8, L1.start[1] + 0.3)).label("M")
        d += e.Line().at(L2.start).right().length(1.4).label("I2 →", loc="top")
        d += (RL := e.Resistor().down().label("ZL", loc="bot"))
        d += e.Line().left().tox(L2.end)
    save(d, "coupled")


def build_all():
    for f in (fig_series, fig_parallel, fig_mesh, fig_thev, fig_wye, fig_lowpass, fig_twoport, fig_tnet, fig_pinet, fig_coupled):
        try:
            f()
        except Exception as ex:
            print("figure failed:", f.__name__, ex)


if __name__ == "__main__":
    build_all()

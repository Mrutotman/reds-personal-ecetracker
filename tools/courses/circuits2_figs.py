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
        d += e.Dot(open=True).label("1", loc="left")
        d += e.Line().right().label("$I_1$ →", fontsize=11)
        d += (B := e.Ic(pins=[e.IcPin(name="", side="left", slot="1/1"), e.IcPin(name="", side="right", slot="1/1")], size=(2.2, 2.0), label="two-port").anchor("inL1") if False else e.Rect(corner1=(2, 0.9), corner2=(4.6, -2.9), label="two-port"))
        d += e.Line().at((4.6, 0)).right().label("← $I_2$", fontsize=11)
        d += e.Dot(open=True).label("2", loc="right")
        d += e.Line().at((0, -2)).right().length(2)
        d += e.Line().at((4.6, -2)).right().length(2)
        d += e.Dot(open=True).at((0, -2)).label("1'", loc="left")
        d += e.Dot(open=True).at((6.6, -2)).label("2'", loc="right")
        d += e.Label().at((-0.6, -1)).label("$V_1$")
        d += e.Label().at((7.2, -1)).label("$V_2$")
    save(d, "twoport")


def build_all():
    for f in (fig_series, fig_parallel, fig_mesh, fig_thev, fig_wye, fig_lowpass):
        try:
            f()
        except Exception as ex:
            print("figure failed:", f.__name__, ex)


if __name__ == "__main__":
    build_all()

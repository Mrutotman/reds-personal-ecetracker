"""Circuit figures for Circuits 1 (schemdraw -> SVG in content/circuits1/fig/)."""
import schemdraw
import schemdraw.elements as e
from pathlib import Path

schemdraw.use("svg")
OUT = Path(__file__).resolve().parents[2] / "content" / "circuits1" / "fig"


def save(d, name):
    OUT.mkdir(parents=True, exist_ok=True)
    d.save(str(OUT / f"{name}.svg"), transparent=False)


def fig_series():
    with schemdraw.Drawing(show=False) as d:
        d.config(fontsize=13, unit=2.5)
        d += (V := e.SourceV().up().label("Vs"))
        d += e.Resistor().right().label("$R_1$").label(["+", "$v_1$", "−"], loc="bot", fontsize=11)
        d += e.Resistor().down().label("$R_2$").label(["+", "$v_2$", "−"], loc="bot", fontsize=11)
        d += e.Line().left().tox(V.start)
        d += e.CurrentLabelInline(direction="in").at(V).label("$I$")
    save(d, "series")


def fig_mesh2():
    with schemdraw.Drawing(show=False) as d:
        d.config(fontsize=13, unit=2.6)
        d += (V1 := e.SourceV().up().label("$V_1$"))
        d += e.Resistor().right().label("$R_1$")
        d.push()
        d += e.Resistor().down().label("$R_3$", loc="bot")
        d += e.Line().left().tox(V1.start)
        d.pop()
        d += e.Resistor().right().label("$R_2$")
        d += e.SourceV().down().reverse().label("$V_2$", loc="bot")
        d += e.Line().left().length(d.unit)
        d += e.Label().at((1.2, 0.45)).label("$I_1$ (cw)", fontsize=11)
        d += e.Label().at((4.1, 0.45)).label("$I_2$ (cw)", fontsize=11)
    save(d, "mesh2")


def fig_millman():
    with schemdraw.Drawing(show=False) as d:
        d.config(fontsize=13, unit=2.6)
        d += (V1 := e.SourceV().up().label("$V_1$"))
        d += e.Resistor().right().label("$R_1$")
        d += e.Dot().label("$A$", loc="top")
        d.push()
        d += e.Resistor().down().label("$R_3$", loc="bot")
        d += e.Line().left().tox(V1.start)
        d.pop()
        d += e.Resistor().right().label("$R_2$")
        d += e.SourceV().down().reverse().label("$V_2$", loc="bot")
        d += e.Line().left().length(d.unit)
        d += e.Ground().at(V1.start)
    save(d, "millman")


def fig_thevenin():
    with schemdraw.Drawing(show=False) as d:
        d.config(fontsize=13, unit=2.6)
        d += (V := e.SourceV().up().label("Vs"))
        d += e.Resistor().right().label("$R_1$")
        d.push()
        d += e.Resistor().down().label("$R_2$", loc="bot")
        d += e.Line().left().tox(V.start)
        d.pop()
        d += e.Resistor().right().label("$R_3$")
        d += e.Dot(open=True).label("$a$", loc="right")
        d += e.Gap().down().label(["", "RL", ""])
        d += e.Dot(open=True).label("$b$", loc="right")
        d += e.Line().left().length(d.unit * 2)
    save(d, "thevenin")


def fig_rc():
    with schemdraw.Drawing(show=False) as d:
        d.config(fontsize=13, unit=2.6)
        d += (V := e.SourceV().up().label("Vs"))
        d += e.Switch(action="close").right().label("$t=0$")
        d += e.Resistor().right().label("$R$")
        d += e.Capacitor().down().label("C").label(["+", "vC", "−"], loc="bot")
        d += e.Line().left().tox(V.start)
    save(d, "rc")


def fig_rlc():
    with schemdraw.Drawing(show=False) as d:
        d.config(fontsize=13, unit=2.4)
        d += (V := e.SourceV().up().label("Vs"))
        d += e.Resistor().right().label("$R$")
        d += e.Inductor().right().label("$L$")
        d += e.Capacitor().down().label("$C$", loc="bot")
        d += e.Line().left().tox(V.start)
    save(d, "rlc")


def fig_bridge():
    with schemdraw.Drawing(show=False) as d:
        d.config(fontsize=12, unit=2.2)
        d += (bot0 := e.Dot())
        d += (S := e.SourceV().up().length(3.1).label("V"))
        d += e.Line().right().length(2.2)
        d += (top := e.Dot())
        d += e.Resistor().theta(-135).length(2.2).label("$R_1$")
        d += (L := e.Dot().label("c", loc="left"))
        d += e.Resistor().theta(-45).length(2.2).label("$R_3$")
        d += (bot := e.Dot())
        d += e.Resistor().at(top.center).theta(-45).length(2.2).label("$R_2$", loc="bot")
        d += (Rr := e.Dot().label("d", loc="right"))
        d += e.Resistor().theta(-135).length(2.2).label("Rx", loc="bot")
        d += e.Line().at(L.center).to(Rr.center).color("#888").label("G", loc="bot")
        d += e.Line().at(bot.center).to(bot0.center)
    save(d, "bridge")


def fig_deltawye():
    with schemdraw.Drawing(show=False) as d:
        d.config(fontsize=12, unit=2.2)
        d += (a := e.Dot().label("$a$", loc="left"))
        d += e.Resistor().theta(-60).label("$R_1$", loc="bot")
        d += (c := e.Dot().label("$c$", loc="bot"))
        d += e.Resistor().theta(60).label("$R_2$", loc="bot")
        d += (b := e.Dot().label("$b$", loc="right"))
        d += e.Resistor().at(b.center).to(a.center).label("$R_3$", loc="top")
        d += e.Label().at((5.2, -0.9)).label("⇒", fontsize=20)
        d += (a2 := e.Dot().at((6.3, 0)).label("$a$", loc="left"))
        d += e.Resistor().right().length(1.6).label("Ra")
        d += (n := e.Dot())
        d += e.Resistor().right().length(1.6).label("Rb")
        d += e.Dot().label("$b$", loc="right")
        d += e.Resistor().at(n.center).down().length(1.6).label("Rc", loc="bot")
        d += e.Dot().label("$c$", loc="bot")
    save(d, "deltawye")


def build_all():
    for f in (fig_series, fig_mesh2, fig_millman, fig_thevenin, fig_rc, fig_rlc, fig_bridge, fig_deltawye):
        f()


if __name__ == "__main__":
    build_all()

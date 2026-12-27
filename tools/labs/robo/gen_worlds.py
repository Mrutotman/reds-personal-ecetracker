"""Writes robo_labs/worlds/*.sdf. Run: python3 tools/labs/robo/gen_worlds.py"""
import pathlib
OUT = pathlib.Path(__file__).parent / "robo_labs" / "worlds"
def P(n, c, body=""): return f'    <plugin filename="ignition-gazebo-{n}-system" name="ignition::gazebo::systems::{c}">{body}</plugin>\n'
def world(name, body, step=.002):
    s = f'<?xml version="1.0"?>\n<sdf version="1.8">\n  <world name="{name}">\n    <physics name="p" type="ode"><max_step_size>{step}</max_step_size><real_time_factor>1.0</real_time_factor></physics>\n'
    s += P("physics", "Physics") + P("user-commands", "UserCommands") + P("scene-broadcaster", "SceneBroadcaster") + P("sensors", "Sensors", "<render_engine>ogre2</render_engine>")
    s += '    <light type="directional" name="sun"><pose>0 0 10 0 0 0</pose><cast_shadows>false</cast_shadows><diffuse>0.9 0.9 0.9 1</diffuse><specular>0.1 0.1 0.1 1</specular><direction>-0.3 0.2 -0.9</direction></light>\n'
    s += box("ground", (0, 0, -.05), (40, 40, .1), (.75, .75, .75)) + body + "  </world>\n</sdf>\n"; (OUT / f"{name}.sdf").write_text(s)
def box(n, p, d, c, static=True, m=.1):
    g = f'<geometry><box><size>{d[0]:g} {d[1]:g} {d[2]:g}</size></box></geometry>'; k = " ".join(f"{x:g}" for x in c) + " 1"
    i = "" if static else f'<inertial><mass>{m}</mass><inertia><ixx>{m*(d[1]**2+d[2]**2)/12:.2e}</ixx><iyy>{m*(d[0]**2+d[2]**2)/12:.2e}</iyy><izz>{m*(d[0]**2+d[1]**2)/12:.2e}</izz></inertia></inertial>'
    return f'    <model name="{n}"><static>{"true" if static else "false"}</static><pose>{p[0]:g} {p[1]:g} {p[2]:g} 0 0 0</pose><link name="link">{i}<collision name="c">{g}</collision><visual name="v">{g}<material><ambient>{k}</ambient><diffuse>{k}</diffuse></material></visual></link></model>\n'
R, G, B, W, O = (.85, .05, .05), (.05, .6, .1), (.05, .1, .8), (.9, .87, .8), (.45, .35, .25)
world("empty", "")
world("post", box("post", (2.0, 1.0, .25), (.12, .12, .5), O))
def wall(n, x1, y1, x2, y2): return box(n, ((x1 + x2) / 2, (y1 + y2) / 2, .3), (abs(x2 - x1) + .1, abs(y2 - y1) + .1, .6), W)
rooms = wall("w_s", -1, -3, 7, -3) + wall("w_n", -1, 3, 7, 3) + wall("w_w", -1, -3, -1, 3) + wall("w_e", 7, -3, 7, 3)
rooms += wall("mid1", 3, -3, 3, -2) + wall("mid2", 3, -1, 3, 1) + wall("mid3", 3, 2, 3, 3) + wall("div", 3, 0, 7, 0)
rooms += box("cabinet", (.9, -2.55, .3), (1.0, .6, .6), O) + box("pillar", (1.4, 1.3, .3), (.3, .3, .6), O) + box("table", (5.2, 1.6, .3), (.8, .5, .6), O)
world("rooms", rooms + box("red_cube", (6.0, -2.2, .15), (.3, .3, .3), R) + box("blue_cube", (6.4, 2.4, .15), (.3, .3, .3), B))
cam = '    <model name="table_camera"><static>true</static><pose>0.5 0 1.2 0 1.570796 0</pose><link name="link"><sensor name="camera" type="camera"><topic>camera/image</topic><update_rate>10</update_rate><always_on>1</always_on><camera><horizontal_fov>1.0</horizontal_fov><image><width>640</width><height>480</height></image><clip><near>0.1</near><far>5</far></clip></camera></sensor></link></model>\n'
world("blocks", cam + "".join(box(n, p, (.05, .05, .05), c) for n, p, c in (("red_block", (.6, .15, .025), R), ("green_block", (.4, -.2, .025), G), ("blue_block", (.7, -.1, .025), B))))
world("arm", "", .001)

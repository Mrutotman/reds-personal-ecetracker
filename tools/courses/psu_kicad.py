"""Makes the KiCad project of the final project (tools/labs/psu/board): starter, and the finished one in solutions/board. Needs KiCad 7."""
import re, os, uuid, json, sys, pcbnew
from pcbnew import VECTOR2I, FromMM as mm
HERE=os.path.dirname(os.path.abspath(__file__)); LAB=os.path.join(HERE,"../labs/psu"); SYM="/usr/share/kicad/symbols/"; FPD="/usr/share/kicad/footprints/"; NS=uuid.UUID("6d2f0c8e-0352-4352-9352-ecec35200009"); uid=lambda s:str(uuid.uuid5(NS,s)); ROOT=uid("root")
def lib(name):
    l,n=name.split(":"); t=open(SYM+l+".kicad_sym").read(); i=t.index(f'(symbol "{n}" '); d=0; j=i; q=False
    while True:
        c=t[j]
        if c=='"' and t[j-1]!="\\": q=not q
        if not q: d+=(c=="(")-(c==")")
        j+=1
        if d==0: break
    return t[i:j].replace(f'(symbol "{n}" ',f'(symbol "{name}" ',1)
R6="Resistor_SMD:R_0603_1608Metric"; C6="Capacitor_SMD:C_0603_1608Metric"; C12="Capacitor_SMD:C_1206_3216Metric"; TB="TerminalBlock_Phoenix:TerminalBlock_Phoenix_MKDS-1,5-2_1x02_P5.00mm_Horizontal"
# ref: symbol, x, y, turn, mirror, starter value, right value, footprint, nets
P={"J1":("Connector:Screw_Terminal_01x02",71.12,86.36,0,"y","9-15V IN",None,TB,["/VIN_J","GND"]),
"F1":("Device:Fuse",91.44,86.36,90,"","3A",None,"Fuse:Fuse_1206_3216Metric",["/VIN_J","/VIN"]),
"C1":("Device:C",111.76,92.71,0,"","1u","10u",C12,["/VIN","GND"]),
"R3":("Device:R",129.54,90.17,0,"","100k",None,R6,["/VIN","/EN"]),
"U1":("Regulator_Switching:AP63200WU",152.4,88.9,0,"","AP63200WU",None,"Package_TO_SOT_SMD:TSOT-23-6",["/FB","/EN","/VIN","GND","/SW","/BST"]),
"C3":("Device:C",173.99,88.9,90,"","100n",None,C6,["/BST","/SW"]),
"L1":("Device:L",189.23,86.36,90,"","3.3u","10u","Inductor_SMD:L_Coilcraft_XAL6060-XXX",["/SW","/VOUT"]),
"R1":("Device:R",203.2,92.71,0,"","47k","52.3k",R6,["/VOUT","/FB"]),
"R2":("Device:R",203.2,102.87,0,"","10k",None,R6,["/FB","GND"]),
"C4":("Device:C",215.9,92.71,0,"","22u",None,C12,["/VOUT","GND"]),
"C5":("Device:C",228.6,92.71,0,"","22u",None,C12,["/VOUT","GND"]),
"R4":("Device:R",241.3,92.71,0,"","1k",None,R6,["/VOUT","/LED"]),
"D1":("Device:LED",241.3,102.87,90,"","GREEN",None,"LED_SMD:LED_0603_1608Metric",["GND","/LED"]),
"J2":("Connector:Screw_Terminal_01x02",261.62,86.36,0,"","5V OUT",None,TB,["/VOUT","GND"])}
def sheet(good):
    use=sorted({v[0] for v in P.values()}|{"power:GND","power:PWR_FLAG"}); o=[f'(kicad_sch (version 20230121) (generator eeschema)\n  (uuid {ROOT})\n  (paper "A4")\n  (title_block (title "Buck converter 9-15 V to 5 V, 2 A") (date "") (rev "1") (company "ECEN 352"))\n  (lib_symbols\n'+"\n".join("    "+lib(u) for u in use)+"\n  )"]
    W=[(76.2,93.98,83.82,93.98),(76.2,86.36,87.63,86.36),(95.25,86.36,142.24,86.36),(76.2,88.9,76.2,96.52),(111.76,86.36,111.76,88.9),(129.54,93.98,137.16,93.98),(137.16,93.98,137.16,91.44),(137.16,91.44,142.24,91.44),(162.56,86.36,185.42,86.36),(162.56,88.9,170.18,88.9),(177.8,88.9,177.8,86.36),(193.04,86.36,256.54,86.36),
       (162.56,91.44,182.88,91.44),(182.88,91.44,182.88,96.52),(182.88,96.52,203.2,96.52),(203.2,96.52,203.2,99.06),(241.3,96.52,241.3,99.06),(256.54,88.9,256.54,96.52)]+[(x,86.36,x,88.9) for x in(203.2,215.9,228.6,241.3)]
    JN=[(76.2,93.98),(111.76,86.36),(129.54,86.36),(177.8,86.36),(203.2,86.36),(203.2,96.52),(215.9,86.36),(228.6,86.36),(241.3,86.36),(101.6,86.36)]
    for x,y in JN: o.append(f'  (junction (at {x} {y}) (diameter 0) (color 0 0 0 0) (uuid {uid(f"j{x}{y}")}))')
    cut=[]
    for x1,y1,x2,y2 in W:
        q=sorted({(x1,y1),(x2,y2)}|{(x,y) for x,y in JN if min(x1,x2)<=x<=max(x1,x2) and min(y1,y2)<=y<=max(y1,y2)}); cut+=[(*a,*b) for a,b in zip(q,q[1:])]
    for w in cut: o.append(f'  (wire (pts (xy {w[0]} {w[1]}) (xy {w[2]} {w[3]})) (stroke (width 0) (type default)) (uuid {uid("w%s"%(w,))}))')
    for n,x,y in(("VIN_J",78.74,86.36),("VIN",116.84,86.36),("EN",138.0,91.44),("SW",165.1,86.36),("BST",163.83,88.9),("FB",185.42,96.52),("VOUT",246.38,86.36),("LED",241.3,97.79)): o.append(f'  (label "{n}" (at {x} {y} 0) (fields_autoplaced) (effects (font (size 1.27 1.27)) (justify left bottom)) (uuid {uid("l"+n)}))')
    def sym(ref,s,x,y,r,mir,val,fp,npin,hide=False):
        side=ref[0] in "RCLDF" and ref!="U1"; vert=r==0 or ref=="D1"; a,b=((x+2.54,y-1.27,x+2.54,y+1.27) if side and vert else (x,y-5.08,x,y-2.54) if ref!="U1" else (x-6.35,y-6.35,x+3,y-6.35))[:2],((x+2.54,y-1.27,x+2.54,y+1.27) if side and vert else (x,y-5.08,x,y-2.54) if ref!="U1" else (x-6.35,y-6.35,x+3,y-6.35))[2:]
        if ref in("J1","J2"): a,b=(x,y-5.08),(x-(4 if ref=="J1" else 0),y+7.62)
        if ref=="C3": a,b=(x,y-6.35),(x,y-4.1)
        if ref=="D1": a,b=(x+6.35,y-1.27),(x+6.35,y+1.27)
        if s.startswith("power"): a,b=(x,y),(x,y+3.81 if "GND" in s else y-3.81)
        j=" (justify left)" if side and vert and ref!="D1" else ""; an=(r if side and not vert else 0); an=90 if side and not vert else (90 if ref=="D1" else 0)
        o.append(f'''  (symbol (lib_id "{s}") (at {x} {y} {r}){f" (mirror {mir})" if mir else ""} (unit 1) (in_bom yes) (on_board yes) (dnp no) (uuid {uid(ref)})
    (property "Reference" "{ref}" (at {a[0]} {a[1]:.2f} {an}) (effects (font (size 1.27 1.27)){j}{" hide" if hide else ""}))
    (property "Value" "{val}" (at {b[0]} {b[1]:.2f} {an}) (effects (font (size 1.27 1.27)){j}))
    (property "Footprint" "{fp}" (at {x} {y} 0) (effects (font (size 1.27 1.27)) hide))
    (property "Datasheet" "~" (at {x} {y} 0) (effects (font (size 1.27 1.27)) hide))
'''+"".join(f'    (pin "{k}" (uuid {uid(ref+str(k))}))\n' for k in range(1,npin+1))+f'    (instances (project "converter" (path "/{ROOT}" (reference "{ref}") (unit 1))))\n  )')
    for r,(s,x,y,a,m,v,v2,fp,n) in P.items(): sym(r,s,x,y,a,m,(v2 if good and v2 else v),fp,len(n))
    for i,(x,y) in enumerate([(76.2,96.52),(111.76,96.52),(152.4,96.52),(203.2,106.68),(215.9,96.52),(228.6,96.52),(241.3,106.68),(256.54,96.52)]): sym(f"#PWR{i+1:02d}","power:GND",x,y,0,"","GND","",1,True)
    sym("#FLG01","power:PWR_FLAG",101.6,86.36,0,"","PWR_FLAG","",1,True); sym("#FLG02","power:PWR_FLAG",83.82,93.98,0,"","PWR_FLAG","",1,True)
    o.append('  (sheet_instances (path "/" (page "1")))\n)'); return "\n".join(o)+"\n"
PLACE={"J1":(2.5,12,-90),"F1":(11.3,10,0),"C1":(19,17.6,0),"R3":(14.6,14,0),"U1":(19,14,0),"C3":(21.6,11.3,0),"L1":(28,14,0),"R1":(17,10.4,-90),"R2":(14.9,10.4,90),"C4":(36,20.5,-90),"C5":(40.3,20.5,-90),"R4":(44.6,22.2,-90),"D1":(44.6,25.8,90),"J2":(47,17.5,90)}
OUT=dict(x0=-2.5,y0=0,x1=52,y1=30)
def board(good,path):
    b=pcbnew.BOARD(); nets={}; X,Y=100,80; at=lambda x,y:VECTOR2I(mm(X+x),mm(Y+y))
    for n in dict.fromkeys(q for v in P.values() for q in v[8]): nets[n]=pcbnew.NETINFO_ITEM(b,n); b.Add(nets[n])
    ds=b.GetDesignSettings(); ds.m_TrackMinWidth=mm(.2); ds.m_CopperEdgeClearance=mm(.4)
    for x1,y1,x2,y2 in [(OUT["x0"],OUT["y0"],OUT["x1"],OUT["y0"]),(OUT["x1"],OUT["y0"],OUT["x1"],OUT["y1"]),(OUT["x1"],OUT["y1"],OUT["x0"],OUT["y1"]),(OUT["x0"],OUT["y1"],OUT["x0"],OUT["y0"])]:
        s=pcbnew.PCB_SHAPE(b); s.SetShape(pcbnew.SHAPE_T_SEGMENT); s.SetLayer(pcbnew.Edge_Cuts); s.SetStart(at(x1,y1)); s.SetEnd(at(x2,y2)); s.SetWidth(mm(.1)); b.Add(s)
    for i,(r,v) in enumerate(P.items()):
        l,n=v[7].split(":"); f=pcbnew.FootprintLoad(FPD+l+".pretty",n); f.SetFPID(pcbnew.LIB_ID(l,n)); b.Add(f); f.SetReference(r); f.SetValue(v[6] if good and v[6] else v[5]); f.SetPath(pcbnew.KIID_PATH("/"+uid(r)))
        x,y,a=PLACE[r] if good else (62+(i%4)*14,3+(i//4)*13,0); f.SetPosition(at(x,y)); f.SetOrientationDegrees(a)
        for p in f.Pads(): p.SetNet(nets[v[8][int(p.GetNumber())-1]])
        t=f.Reference(); t.SetTextSize(VECTOR2I(mm(.8),mm(.8))); t.SetTextThickness(mm(.13))
    if good:
        def zone(n,pts,layer,pr,full=True):
            z=pcbnew.ZONE(b); z.SetNet(nets[n]); z.SetLayer(layer); o=z.Outline(); o.NewOutline(); [o.Append(mm(X+x),mm(Y+y)) for x,y in pts]; z.SetAssignedPriority(pr); z.SetLocalClearance(mm(.25)); z.SetMinThickness(mm(.25)); z.SetPadConnection(pcbnew.ZONE_CONNECTION_FULL if full else pcbnew.ZONE_CONNECTION_THERMAL); z.SetThermalReliefGap(mm(.3)); z.SetThermalReliefSpokeWidth(mm(.6)); b.Add(z)
        zone("/VIN_J",[(.2,8),(10.7,8),(10.7,13.6),(.2,13.6)],pcbnew.F_Cu,3); zone("/VIN",[(12,8.8),(13.6,8.8),(13.6,13),(14.4,13),(14.4,14.6),(18.6,14.6),(18.6,19.2),(12,19.2)],pcbnew.F_Cu,4)
        zone("/SW",[(20.4,13.7),(22,13.7),(22,10.8),(26.8,10.8),(26.8,17),(24.6,17),(22.2,14.3),(20.4,14.3)],pcbnew.F_Cu,5); zone("/VOUT",[(29.2,10.9),(33,10.9),(33,14.6),(50,15.4),(50,19.9),(46,19.9),(46,21.9),(43,21.9),(43,19.9),(29.2,19.9)],pcbnew.F_Cu,3)
        g=[(-2,.5),(51.5,.5),(51.5,29.5),(-2,29.5)]; zone("GND",g,pcbnew.F_Cu,0,False); zone("GND",g,pcbnew.B_Cu,0,False)
        def tr(n,w,*q):
            for u,v in zip(q,q[1:]): t=pcbnew.PCB_TRACK(b); t.SetStart(at(*u)); t.SetEnd(at(*v)); t.SetWidth(mm(w)); t.SetLayer(pcbnew.F_Cu); t.SetNet(nets[n]); b.Add(t)
        tr("/EN",.25,(15.425,14),(17.86,14)); tr("/BST",.3,(20.14,13.05),(20.14,12),(20.825,11.3)); tr("/FB",.25,(14.9,11.225),(17,11.225),(17.86,12.1),(17.86,13.05)); tr("/VOUT",.3,(31,11.4),(31,8.4),(18.175,8.4),(17,9.575)); tr("/LED",.3,(44.6,23.025),(44.6,25))
        for x,y in[(22.2,16.9),(22.2,18.1),(20.5,19.3),(21.6,15.7),(14.9,8.4),(36,24),(37.5,22.8),(40.3,24),(41.8,22.8),(46.3,26.6),(8,22),(28,24),(28,4),(8,4),(46,4)]:
            v=pcbnew.PCB_VIA(b); v.SetPosition(at(x,y)); v.SetDrill(mm(.3)); v.SetWidth(mm(.6)); v.SetNet(nets["GND"]); b.Add(v)
    for s,x,y,h in(("5V 2A",48.5,27.6,1),("ECEN 352 BUCK",24,27.6,1.4)):
        t=pcbnew.PCB_TEXT(b); t.SetText(s); t.SetPosition(at(x,y)); t.SetLayer(pcbnew.F_SilkS); t.SetTextSize(VECTOR2I(mm(h),mm(h))); t.SetTextThickness(mm(h*.15)); b.Add(t)
    pcbnew.SaveBoard(path,b); b=pcbnew.LoadBoard(path)
    if good: pcbnew.ZONE_FILLER(b).Fill(b.Zones())
    pcbnew.SaveBoard(path,b); return b
if __name__=="__main__":
    for good,d in((False,"board"),(True,"solutions/board")):
        d=os.path.join(LAB,d); os.makedirs(d,exist_ok=True); open(d+"/converter.kicad_sch","w").write(sheet(good)); b=board(good,d+"/converter.kicad_pcb")
        pro=json.load(open(d+"/converter.kicad_pro")) if os.path.exists(d+"/converter.kicad_pro") else {}; pro.setdefault("meta",{"filename":"converter.kicad_pro","version":1}); pro["sheets"]=[[ROOT,""]]; json.dump(pro,open(d+"/converter.kicad_pro","w"),indent=1)
        if os.path.exists(d+"/converter.kicad_prl"): os.remove(d+"/converter.kicad_prl")
        if good: pcbnew.WriteDRCReport(b,"/tmp/drc.txt",pcbnew.EDA_UNITS_MILLIMETRES,True); print(open("/tmp/drc.txt").read()[:3500])

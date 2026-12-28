"""Circuit boards of the live bench (tools/labs/psu/bench/boards), made with the Python module of KiCad 7.
Each board: a picture of the copper, mask and print, and a JSON file with the place of each part and pad."""
import pcbnew, json, os, sys, subprocess, re
from pcbnew import VECTOR2I, FromMM as mm
FP="/usr/share/kicad/footprints/"; OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"../labs/psu/bench/boards"); TMP="/tmp/psub"; os.makedirs(TMP,exist_ok=True); os.makedirs(OUT,exist_ok=True)
TB="TerminalBlock_Phoenix:TerminalBlock_Phoenix_MKDS-1,5-2_1x02_P5.00mm_Horizontal"
R="Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal"; E10="Capacitor_THT:CP_Radial_D10.0mm_P5.00mm"; E18="Capacitor_THT:CP_Radial_D18.0mm_P7.50mm"; E12="Capacitor_THT:CP_Radial_D12.5mm_P5.00mm"
TO="Package_TO_SOT_THT:TO-220-3_Vertical"; T92="Package_TO_SOT_THT:TO-92_Inline"; D41="Diode_THT:D_DO-41_SOD81_P10.16mm_Horizontal"; D201="Diode_THT:D_DO-201AD_P15.24mm_Horizontal"
SO8="Package_SO:SOIC-8_3.9x4.9mm_P1.27mm"; C12="Capacitor_SMD:C_1210_3225Metric"; C8="Capacitor_SMD:C_0805_2012Metric"; R8="Resistor_SMD:R_0805_2012Metric"; IHB="Inductor_THT:L_Radial_D21.0mm_P14.61mm_Vishay_IHB-2"
FILM="Capacitor_THT:C_Rect_L13.0mm_W6.0mm_P10.00mm_FKS3_FKP3_MKS4"; DISC="Capacitor_THT:C_Disc_D7.5mm_W5.0mm_P7.50mm"; SNAP="Capacitor_THT:CP_Radial_D25.0mm_P10.00mm_SnapIn"; FUSE="Fuse:Fuseholder_Cylinder-5x20mm_Schurter_FAB_0031-355x_Horizontal_Closed"
SMDR=lambda n:n
# part: ref, footprint, x, y, turn, value, nets of pads 1,2,3..   zone: net, corner points
B={}
B["supply"]=dict(size=(112,62),parts=[("PS1","Converter_ACDC:Converter_ACDC_MeanWell_IRM-60-xx_THT",0,0,0,"IRM-60-12",["L","N","GND","OUT"]),("J2",TB,103,47,90,"12 V OUT",["GND","OUT"])],zones=[("OUT",[(80,38),(109,38),(109,44.4),(90,44.4),(90,48.5),(80,48.5)])],auto=True)
B["linear"]=dict(size=(100,60),parts=[
 ("J1",TB,8,26,-90,"IN 15 V",["IN","GND"]),("C1",E10,22,39,-90,"100u",["IN","GND"]),("Q1",TO,44,13,0,"TIP3055",["B","IN","OUT"]),
 ("RB",R,24,24,0,"RB",["IN","B"]),("Q2",T92,56,27,180,"BC337",["OUT","B","B2"]),("Q3",T92,50,40,0,"BC547",["Z","F","B"]),("D1",D41,56,52,180,"4V7",["Z","GND"]),
 ("R1",R,70,24,-90,"R1",["OUT","F"]),("R2",R,70,38,-90,"R2",["F","GND"]),("C2",E10,81,35,-90,"100u",["OUT","GND"]),("J2",TB,92,37,90,"OUT 9 V",["GND","OUT"])],
 zones=[("IN",[(3,8),(46.4,8),(46.4,18),(30,18),(27,32),(27,41.3),(16,41.3),(16,32),(3,28.4)]),("OUT",[(47.9,8),(97,8),(97,34.4),(86,34.4),(86,37.3),(76,37.3),(76,28),(62,28),(56,24),(47.9,18)])])
B["buck"]=dict(size=(100,60),parts=[
 ("J1",TB,8,24,-90,"IN 12 V",["IN","GND"]),("C1",E12,22,31,-90,"470u 25V",["IN","GND"]),("C3",C12,33,27,-90,"10u",["IN","GND"]),("Q1",TO,40,16,0,"IRFZ44N",["G","IN","SW"]),
 ("D1",D201,49,43,90,"1N5822",["SW","GND"]),("L1",IHB,58,20,0,"L",["SW","OUT"]),("C2",E10,80,31,-90,"C",["OUT","GND"]),("J2",TB,92,36,90,"OUT 5 V",["GND","OUT"]),
 ("U1",SO8,33,46,0,"DRIVER",["HO","VB","VCC","IN1","EN","GND","LO","VS"]),("RG",R8,38,38,90,"10R",["G","HO"]),("C4",C8,24,46,90,"100n",["VCC","GND"])],
 zones=[("IN",[(3,8),(43.6,8),(43.6,20),(36,28),(36,28.6),(28,28.6),(28,34),(16,34),(16,30),(3,27)]),("SW",[(44.4,8),(62,8),(62,24),(53,30),(53,46),(45,46),(45,28),(44.4,22)]),("OUT",[(68,8),(97,8),(97,33.4),(74,33.4),(74,26),(68,26)])])
B["flyback"]=dict(size=(122,66),parts=[
 ("J1",TB,8,26,-90,"HV IN",["HV","PG"]),("F1",FUSE,0,0,0,"T1A",[]),("C1","Capacitor_THT:CP_Radial_D22.0mm_P10.00mm_SnapIn",28,24,-90,"47u 400V",["HV","PG"]),("RSN",R,40,9,0,"RSN",["HV","CL"]),("CCL",FILM,40,16,0,"4n7 630V",["HV","CL"]),("DCL",D41,55,24,180,"UF4007",["CL","D"]),
 ("Q1",TO,42,44,0,"700 V FET",["G","D","PG"]),("U1","Package_DIP:DIP-8_W7.62mm",24,55,90,"CONTROL",["G","PG","a","b","c","d","e","f"]),
 ("U2","Package_DIP:DIP-4_W7.62mm",73,58,180,"PC817",["h","PG","SG","g"]),("CY",DISC,65,8,0,"Y1 2n2",["PG","SG"]),
 ("DO",D201,81,16,0,"SB5100",["SEC","OUT"]),("CO",E12,99,29,-90,"1000u",["OUT","SG"]),("CO2",E12,85,29,-90,"C",["OUT","SG"]),("J2",TB,114,38,90,"12 V OUT",["SG","OUT"])],
 zones=[("HV",[(3,6),(41.5,6),(41.5,18),(56,27),(56,30),(36,27),(16,27),(16,31),(3,28)]),("D",[(43.5,38),(48,28),(60,28),(60,38),(50,47),(43.5,47)]),("OUT",[(90,8),(119,8),(119,35.4),(106,35.4),(106,31.5),(79,31.5),(79,25),(90,22)]),("SEC",[(71,10),(83,10),(83,21),(79,24),(71,24)])],split=70,trafo=(65.5,36))
B["inductor"]=dict(size=(100,60),parts=[
 ("J1",TB,8,24,-90,"IN 24 V",["IN","GND"]),("C1",E12,22,31,-90,"470u 35V",["IN","GND"]),("C3",C12,33,27,-90,"10u",["IN","GND"]),("Q1",TO,40,16,0,"IRFZ44N",["G","IN","SW"]),
 ("D1",D201,49,43,90,"1N5822",["SW","GND"]),("C2",E10,84,31,-90,"220u",["OUT","GND"]),("J2",TB,94,36,90,"OUT 12 V",["GND","OUT"]),
 ("U1",SO8,33,46,0,"DRIVER",["HO","VB","VCC","IN1","EN","GND","LO","VS"]),("RG",R8,38,38,90,"10R",["G","HO"]),("C4",C8,24,46,90,"100n",["VCC","GND"])],
 zones=[("IN",[(3,8),(43.6,8),(43.6,20),(36,28),(36,28.6),(28,28.6),(28,34),(16,34),(16,30),(3,27)]),("SW",[(44.4,8),(60,8),(60,30),(53,32),(53,46),(45,46),(45,28),(44.4,22)]),("OUT",[(75,8),(97,8),(97,33.4),(79,33.4),(75,30)])],trafo=(67.5,25))
B["loop"]=dict(size=(110,60),parts=B["buck"]["parts"][:-3]+[("U1",SO8,33,46,0,"DRIVER",["HO","VB","VCC","IN1","EN","GND","LO","VS"]),("RG",R8,38,38,90,"10R",["G","HO"]),("C4",C8,24,46,90,"100n",["VCC","GND"]),
 ("U2",SO8,66,47,0,"ERROR AMP",["ref","m","ref2","GND","p2","EA","m2","VCC"]),("R1",R8,76,42,0,"R1",["m","OUT"]),("R3",R8,76,46,0,"R3",["y","OUT"]),("CC3",C8,76,50,0,"C3",["m","y"]),("R2",R8,57,43,0,"R2",["z","m"]),("CC1",C8,57,47,0,"C1",["EA","z"]),("CC2",C8,57,51,0,"C2",["EA","m"]),("RL",TO,103,34,-90,"STEP",["s","OUT","GND"])],zones=B["buck"]["zones"][:2]+[("OUT",[(68,8),(97,8),(107,20),(107,35),(98,35),(98,33.4),(85,33.4),(80,36),(79,44),(75.5,44),(75.5,34),(74,33.5),(74,26),(68,26)])])
B["mains"]=dict(size=(176,74),parts=[
 ("J1",TB,8,26,-90,"230 V~",["L","N"]),("F1",FUSE,17,14,0,"T2A",["L","L1"]),("L1","Inductor_THT:L_CommonMode_Toroid_Vertical_L34.3mm_W20.3mm_Px15.24mm_Py22.86mm_Bourns_8100",52,20,0,"LCM",["L1","L2","N","N2"]),
 ("CY1",DISC,60,52,0,"CY",["L2","PE"]),("CY2",DISC,60,61,0,"CY",["N2","PE"]),
 ("LCH","Transformer_THT:Transformer_37x44",102,14,0,"LCH",[]),
 ("BR1","Diode_THT:Diode_Bridge_Vishay_GBU",112,64,0,"GBU4J",["P","A","B","M"]),("C1",SNAP,150,22,-90,"100u 400V",["P","M"]),("J2",TB,167,42,90,"300 V DC",["M","P"])],
 zones=[("P",[(106,56),(134,44),(138,14),(172,14),(172,39.4),(162,39.4),(162,27),(142,27),(138,48),(114.5,59),(114.5,68),(106,68)]),("M",[(124,60),(142,50),(145,29),(160,29),(160,41),(172,41),(172,68),(124,68)])])
B["charger"]=dict(size=(100,58),parts=[
 ("J1","Connector_USB:USB_C_Receptacle_GCT_USB4105-xx-A_16P_TopMnt_Horizontal",6,14,-90,"5 V",[]),("U1","Package_SO:SOIC-8-1EP_3.9x4.9mm_P1.27mm_EP2.29x3mm",30,14,0,"CHARGER",["T","P","GND","VCC","BAT","D","S","CE"]),
 ("C1",C8,19,14,90,"10u",["VCC","GND"]),("C2",C8,41,14,90,"10u",["BAT","GND"]),("RSET",R8,24,22,0,"RSET",["P","GND"]),("RTERM",R8,31,22,0,"RTERM",["T","GND"]),("RA",R8,51,11,0,"RA",["BAT","FB"]),("RB",R8,51,15,0,"RB",["FB","GND"]),
 ("D1","LED_SMD:LED_0805_2012Metric",62,11,0,"RED",["VCC","S"]),("D2","LED_SMD:LED_0805_2012Metric",62,15,0,"GREEN",["VCC","D"]),
 ("BT1","Battery:BatteryHolder_Keystone_1042_1x18650",50,40,0,"18650",["BAT","GND"])],zones=[("VCC",[(3,4),(22,4),(22,15.2),(26,15.2),(26,17),(12,17),(3,17)]),("BAT",[(34,9),(47,5),(51,9),(51,12.5),(46,16),(40,20),(22,28),(18,46),(5,46),(5,30),(33,18)])])
B["project"]=dict(size=(110,60),parts=[x for x in B["loop"]["parts"] if x[0] not in("D1","RL")]+[("Q2",TO,47,38,0,"FET LOW",["LO","SW","GND"])],zones=[B["buck"]["zones"][0],("SW",[(44.4,8),(62,8),(62,24),(54,30),(54,34),(50.8,40),(48.4,40),(45,40),(45,28),(44.4,22)]),B["loop"]["zones"][2]])
T247="Package_TO_SOT_THT:TO-247-3_Vertical"; IHB3="Inductor_THT:L_Radial_D27.9mm_P18.29mm_Vishay_IHB-3"
B["inverter"]=dict(size=(176,80),parts=[
 ("J1",TB,8,30,-90,"400 V DC",["DP","DN"]),("C1",SNAP,28,28,-90,"470u 450V",["DP","DN"]),("Q1",T247,52,20,0,"650 V FET",["g1","DP","A"]),("Q3",T247,76,20,0,"650 V FET",["g3","DP","B"]),("Q2",T247,52,56,0,"650 V FET",["g2","A","DN"]),("Q4",T247,76,56,0,"650 V FET",["g4","B","DN"]),
 ("U1",SO8,44,38,0,"DRIVER 1",["g1","x1","x2","x3","g2","x4","x5","x6"]),("U2",SO8,69,40,0,"DRIVER 2",["g3","y1","y2","y3","g4","y4","y5","y6"]),
 ("L1",IHB3,106,22,0,"L1",["A","M"]),("C2","Capacitor_THT:C_Rect_L31.5mm_W13.0mm_P27.50mm_MKS4",112,60,0,"C",["K","B"]),("RD",R,124,47,-90,"RD",["M","K"]),("L2",IHB,136,22,0,"L2",["M","O"]),("J2",TB,167,42,90,"230 V~",["B","O"])],
 zones=[("DP",[(3,8),(82.8,8),(82.8,26),(70,26),(70,16),(58.8,16),(58.8,26),(42,26),(42,31),(18,31),(18,33),(3,32)]),("A",[(60.4,17),(68.5,17),(68.5,34),(60,46),(58.8,60),(55,60),(55,50),(60.4,40)]),
  ("B",[(84.4,14),(92,14),(92,32),(100,52),(150,52),(160,39.5),(172,39.5),(172,72),(104,72),(92,62),(83,62),(79,60),(79,48),(84.4,40)]),("M",[(118,12),(139,12),(139,34),(130,46.4),(118,46.4)]),("O",[(147,12),(172,12),(172,38.4),(160,38.4),(147,32)]),("DN",[(3,33.5),(20,34.5),(40,34.5),(40,44),(48,50),(48,64),(61,64),(61,53),(66,53),(66,64),(85,64),(85,53),(90,53),(90,76),(3,76)])],jump=("A",(64,18),(106,22)))
def build(name,b):
    W,H=b["size"]; bd=pcbnew.BOARD(); nets={}
    def net(n):
        if n not in nets: nets[n]=pcbnew.NETINFO_ITEM(bd,n); bd.Add(nets[n])
        return nets[n]
    for (x1,y1,x2,y2) in [(0,0,W,0),(W,0,W,H),(W,H,0,H),(0,H,0,0)]:
        s=pcbnew.PCB_SHAPE(bd); s.SetShape(pcbnew.SHAPE_T_SEGMENT); s.SetLayer(pcbnew.Edge_Cuts); s.SetStart(VECTOR2I(mm(x1),mm(y1))); s.SetEnd(VECTOR2I(mm(x2),mm(y2))); s.SetWidth(mm(.1)); bd.Add(s)
    J=dict(size=[W,H],parts=[],trafo=b.get("trafo"))
    for ref,fp,x,y,rot,val,pn in b["parts"]:
        if (x,y)==(0,0) and name!="supply": continue
        lib,n=fp.split(":"); f=pcbnew.FootprintLoad(FP+lib+".pretty",n)
        if not f: sys.exit("no footprint "+fp)
        bd.Add(f); f.SetReference(ref); f.SetValue(val); f.SetPosition(VECTOR2I(mm(x or 50),mm(y or 31)) if name!="supply" or x else VECTOR2I(0,0)); f.SetOrientationDegrees(rot)
        if name=="supply" and ref=="PS1":
            bb=f.GetBoundingBox(False,False); f.SetPosition(VECTOR2I(mm(4)-bb.GetLeft(),mm(5)-bb.GetTop()))
        ps={}
        for p in f.Pads():
            t=p.GetNumber()
            if t.isdigit() and int(t)<=len(pn): p.SetNet(net(pn[int(t)-1]))
            elif t=="9": p.SetNet(net("GND"))
            ps.setdefault(t,[round(pcbnew.ToMM(p.GetPosition().x),2),round(pcbnew.ToMM(p.GetPosition().y),2)])
        f.Value().SetLayer(pcbnew.F_Fab); f.Reference().SetVisible(True)
        m=f.Models(); md=None
        if len(m): 
            q=m[0]; md=dict(name=os.path.basename(q.m_Filename).rsplit(".",1)[0],path=q.m_Filename.split("}/")[1].rsplit(".",1)[0],off=[q.m_Offset.x,q.m_Offset.y,q.m_Offset.z],rot=[q.m_Rotation.x,q.m_Rotation.y,q.m_Rotation.z],scale=[q.m_Scale.x,q.m_Scale.y,q.m_Scale.z])
        P=f.GetPosition(); J["parts"].append(dict(ref=ref,val=val,x=round(pcbnew.ToMM(P.x),2),y=round(pcbnew.ToMM(P.y),2),rot=rot,pads=ps,model=md))
    def zone(n,pts,layer,pr):
        z=pcbnew.ZONE(bd); z.SetNet(net(n)); z.SetLayer(layer); o=z.Outline(); o.NewOutline()
        for x,y in pts: o.Append(mm(x),mm(y))
        z.SetAssignedPriority(pr); z.SetLocalClearance(mm(.6)); z.SetMinThickness(mm(.25)); z.SetPadConnection(pcbnew.ZONE_CONNECTION_FULL if pr else pcbnew.ZONE_CONNECTION_THERMAL); z.SetThermalReliefGap(mm(.5)); z.SetThermalReliefSpokeWidth(mm(1)); bd.Add(z)
    for i,(n,p) in enumerate(b["zones"]): zone(n,p,pcbnew.F_Cu,2+i)
    g={"flyback":[("PG",(1,1,b.get("split",0)-6,H-1)),("SG",(b.get("split",0)+8,1,W-1,H-1))],"mains":[],"inverter":[]}.get(name,[("GND",(1,1,W-1,H-1))])
    for n,(x1,y1,x2,y2) in g: zone(n,[(x1,y1),(x2,y1),(x2,y2),(x1,y2)],pcbnew.F_Cu,0)
    # thin tracks for the small nets: from pad to pad
    big={z[0] for z in b["zones"]}|{x[0] for x in g}; pads={}
    for p in bd.GetPads():
        if p.GetNetname() and p.GetNetname() not in big: pads.setdefault(p.GetNetname(),[]).append(p)
    for n,l in pads.items():
        for a,c in zip(l,l[1:]):
            A,C=a.GetPosition(),c.GetPosition(); dx,dy=C.x-A.x,C.y-A.y; k=min(abs(dx),abs(dy)); M=VECTOR2I(int(C.x-(k if dx>0 else -k)),A.y) if abs(dx)>abs(dy) else VECTOR2I(A.x,int(C.y-(k if dy>0 else -k)))
            for s,e in((A,M),(M,C)):
                if s!=e: t=pcbnew.PCB_TRACK(bd); t.SetStart(s); t.SetEnd(e); t.SetWidth(mm(2.4 if name=="mains" else .5)); t.SetLayer(pcbnew.F_Cu); t.SetNet(a.GetNet()); bd.Add(t)
    if "jump" in b:
        n,q,e=b["jump"]
        for u,v in(((q[0],q[1]),(q[0]+8,4.5)),((q[0]+8,4.5),(e[0]-14,4.5)),((e[0]-14,4.5),e)):
            t=pcbnew.PCB_TRACK(bd); t.SetStart(VECTOR2I(mm(u[0]),mm(u[1]))); t.SetEnd(VECTOR2I(mm(v[0]),mm(v[1]))); t.SetWidth(mm(5)); t.SetLayer(pcbnew.B_Cu); t.SetNet(net(n)); bd.Add(t)
    tx=pcbnew.PCB_TEXT(bd); tx.SetText({"inverter":"ECEN 452  ","fpga":"ECEN 362  "}.get(name,"ECEN 352  ")+name.upper()); tx.SetPosition(VECTOR2I(mm(W-9),mm(H-3))); tx.SetLayer(pcbnew.F_SilkS); tx.SetTextSize(VECTOR2I(mm(1.8),mm(1.8))); tx.SetTextThickness(mm(.3)); tx.SetHorizJustify(pcbnew.GR_TEXT_H_ALIGN_RIGHT); bd.Add(tx)
    f=f"{TMP}/{name}.kicad_pcb"; pcbnew.SaveBoard(f,bd); bd=pcbnew.LoadBoard(f); pcbnew.ZONE_FILLER(bd).Fill(bd.Zones()); pcbnew.SaveBoard(f,bd); json.dump(J,open(f"{OUT}/{name}.json","w"),separators=(",",":")); picture(f,f"{OUT}/{name}.webp",W,H); return J
def picture(f,out,W,H,px=16):
    from PIL import Image, ImageFilter; import numpy as np
    L={}; cut=None
    for l in("Edge.Cuts","F.Cu","F.Mask","F.Silkscreen"):
        s=f"{TMP}/{l}.svg"; subprocess.run(["kicad-cli","pcb","export","svg","-l",l if l=="Edge.Cuts" else l+",Edge.Cuts","--black-and-white","--exclude-drawing-sheet","--page-size-mode","2","-o",s,f],check=True,stdout=subprocess.DEVNULL)
        p=s[:-3]+"png"; subprocess.run(["rsvg-convert","-w",str(int(W*px*1.1)),"--keep-aspect-ratio","-b","white",s,"-o",p],check=True); im=Image.open(p).convert("L")
        if l=="Edge.Cuts": y,x=np.where(np.asarray(im)<128); cut=(x.min(),y.min(),x.max()+1,y.max()+1); continue   # parts can stand over the edge: cut the picture to the board
        a=255-np.asarray(im.crop(cut).resize((int(W*px),int(H*px)),Image.LANCZOS)).astype(np.float32); L[l]=(a/255)[...,None]
    cu,mk,sk=L["F.Cu"],L["F.Mask"],L["F.Silkscreen"]; c=lambda *v:np.array(v,np.float32)
    e=np.asarray(Image.fromarray((cu[...,0]*255).astype("uint8")).filter(ImageFilter.GaussianBlur(1.4))).astype(np.float32)/255; edge=(e-np.roll(e,(2,2),(0,1)))[...,None]
    im=c(9,62,40)*(1-cu)+c(20,98,58)*cu; im=im+edge*60; n=np.random.default_rng(1).normal(0,1.2,im.shape[:2])[...,None]; im+=n
    pad=c(196,199,200)*cu+c(150,140,95)*(1-cu); im=im*(1-mk)+pad*mk; im=im*(1-sk*(1-mk))+c(236,238,232)*sk*(1-mk)
    Image.fromarray(np.clip(im,0,255).astype("uint8")).save(out,quality=86)
if __name__=="__main__":
    ms=set()
    for n in (sys.argv[1:] or B): 
        for p in build(n,B[n])["parts"]: ms.add(p["model"]["path"] if p["model"] else "-")
    print("\n".join(sorted(ms)))

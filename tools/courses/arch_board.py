"""The FPGA board of the live computer (tools/labs/arch/computer): made with KiCad 7, see psu_boards.py."""
import os, psu_boards as b
b.OUT=os.path.join(b.HERE if hasattr(b,"HERE") else os.path.dirname(os.path.abspath(__file__)),"../labs/arch/computer/board"); os.makedirs(b.OUT,exist_ok=True)
L8="LED_SMD:LED_0805_2012Metric"; R6="Resistor_SMD:R_0603_1608Metric"; C6="Capacitor_SMD:C_0603_1608Metric"; X0,Y0=46,31
def net(i): return f"n{i}"
fp=[net(i) for i in range(1,145)]; P=[("U1","Package_QFP:LQFP-144_20x20mm_P0.5mm",X0,Y0,0,"YOUR CPU",fp)]
for i in range(8): P+= [(f"D{i+1}",L8,27+i*4.2,54,90,"",["GND",f"k{i}"]),(f"R{i+1}",R6,27+i*4.2,49.2,90,"330",[f"k{i}",net(39+i*4)])]
P+=[("J3","Connector_PinHeader_2.54mm:PinHeader_2x20_P2.54mm_Vertical",22,6.5,90,"GPIO",[net(143-i//2*1) if i%2 else "GND" for i in range(40)]),
 ("U2","Package_SO:SOIC-8_3.9x4.9mm_P1.27mm",24,37,0,"FLASH",[net(22),net(24),"V33","GND",net(34),net(32),net(30),net(28)]),
 ("J1","Connector_USB:USB_C_Receptacle_GCT_USB4105-xx-A_16P_TopMnt_Horizontal",5,24,-90,"USB",[]),("U3","Package_SO:SSOP-28_5.3x10.2mm_P0.65mm",19,20,0,"USB BRIDGE",["u%d"%i if i<13 else net(2+(i-14)) for i in range(28)]),
 ("U4","Package_TO_SOT_SMD:SOT-223-3_TabPin2",9,42,0,"3V3",["GND","V33","V5"]),("Y1","Oscillator:Oscillator_SMD_Abracon_ASV-4Pin_7.0x5.1mm",13,52,0,"25 MHz",["e","GND","ck","e2"]),
 ("J2","Connector_Dsub:DSUB-15-HD_Female_Horizontal_P2.29x1.98mm_EdgePinOffset3.03mm_Housed_MountingHolesOffset4.94mm",79,24,90,"VGA",["vr","vg","vb","","GND","GND","GND","GND","","GND","","","vh","vv",""])]
for i in range(6): P.append((f"R{11+i}",R6,66,21+i*2.6,0,"270",[net(104-i*4),["vr","vg","vb","vh","vv","x"][i]]))
for i in range(4): P.append((f"S{i+1}","Button_Switch_THT:SW_PUSH_6mm",61+(i%2)*8.8,43+(i//2)*7.5-1,0,"",[net(74+i),"GND"]))
for i,(x,y,r) in enumerate([(33.5,20,90),(33.5,42,90),(58.5,20,90),(58.5,43,90),(40,18.4,0),(52,18.4,0),(6,48,0),(6,35,0)]): P.append((f"C{i+1}",C6,x,y,r,"100n",[f"c{i}","GND"]))
b.B={"fpga":dict(size=(92,60),parts=P,zones=[],)}
if __name__=="__main__":
    J=b.build("fpga",b.B["fpga"]); print("\n".join(sorted({p["model"]["path"] for p in J["parts"] if p["model"]})))

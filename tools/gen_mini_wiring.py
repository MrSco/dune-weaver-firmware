# Generates docs/mini-wiring.svg: python3 tools/gen_mini_wiring.py docs/mini-wiring.svg
# Render the PNG with headless Chrome: chrome --headless=new --window-size=1680,1420 --screenshot=docs/mini-wiring.png docs/mini-wiring.svg
import sys
W,H=1680,1420
o=[]
def a(s): o.append(s)
def t(x,y,s,size=18,anchor="start",weight="normal",fill="#1d232b",style=""):
    s=s.replace("&","&amp;").replace("<","&lt;")
    a(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}" fill="{fill}" {style}>{s}</text>')
def line(pts,color,w=4,dash=None):
    d=" ".join(f"{x},{y}" for x,y in pts)
    da=f' stroke-dasharray="{dash}"' if dash else ""
    a(f'<polyline points="{d}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"{da}/>')
def dot(x,y,c): a(f'<circle cx="{x}" cy="{y}" r="6" fill="{c}"/>')
RED="#d62828"; BLK="#222"; SIG=["#f77f00","#e9c46a","#2a9d8f","#3a86ff"]; LED="#9b5de5"
a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Arial, Helvetica, sans-serif">')
a(f'<rect width="{W}" height="{H}" fill="#ffffff"/>')
t(1110,62,"Dune Weaver Mini wiring",34,"middle","bold")
t(1110,96,"ESP32 DevKit + 2x 28BYJ-48 / ULN2003 + optional WS2812 / SK6812 (RGBW) LED strip",18,"middle",fill="#555")

# ESP32 board
bx0,bx1,by0,by1=650,950,160,960
a(f'<rect x="{bx0}" y="{by0}" width="{bx1-bx0}" height="{by1-by0}" rx="14" fill="#1b4965" stroke="#0d2c3d" stroke-width="3"/>')
a(f'<rect x="{bx0+75}" y="{by0+18}" width="150" height="120" rx="6" fill="#c9ced6" stroke="#7a8490" stroke-width="2"/>')
t(800,by0+70,"ESP32-WROOM",17,"middle","bold","#333")
t(800,by0+95,"module",15,"middle",fill="#333")
t(800,560,"ESP32",30,"middle","bold","#fff")
t(800,592,"DevKit",22,"middle",fill="#fff")
t(800,622,"(Freenove WROOM)",16,"middle",fill="#cfe3f0")
a(f'<rect x="{bx0+115}" y="{by1-30}" width="70" height="30" rx="4" fill="#9aa3ad"/>')
t(800,by1+24,"USB",15,"middle",fill="#555")
left=["3V3","EN","VP","VN","34","35","32","33","25","26","27","14","12","GND","13","D2","D3","CMD","5V"]
right=["GND","23","22","TX","RX","21","GND","19","18","5","17","16","4","0","2","15","D1","D0","CLK"]
used={"32":LED,"26":SIG[2],"27":SIG[3],"14":SIG[0],"12":SIG[1],"16":SIG[0],"17":SIG[1],"18":SIG[2],"19":SIG[3]}
L={};R={}
for i,n in enumerate(left):
    y=200+i*40; L[n]=L.get(n,y)
    c=used.get(n,"#e5e5e5"); 
    if n=="5V": c=RED
    if n=="GND" and i==13: c=BLK
    a(f'<rect x="{bx0-9}" y="{y-9}" width="18" height="18" rx="3" fill="{c}" stroke="#0d2c3d"/>')
    t(bx0+18,y+6,n if not n.isdigit() else "GPIO"+n if n in used else n,15,fill="#fff" if (n in used or n in("5V","GND")) and not (n=="GND" and i!=13) else "#9fb8c8")
for i,n in enumerate(right):
    y=200+i*40; R.setdefault(n,y)
    c=used.get(n,"#e5e5e5")
    a(f'<rect x="{bx1-9}" y="{y-9}" width="18" height="18" rx="3" fill="{c}" stroke="#0d2c3d"/>')
    t(bx1-18,y+6,"GPIO"+n if n in used else n,15,"end",fill="#fff" if n in used else "#9fb8c8")
t(800,by1-50,"pin order varies by board:",13,"middle",fill="#cfe3f0")
t(800,by1-34,"follow the printed labels",13,"middle",fill="#cfe3f0")

def uln(x0,y0,title,sub,side):
    w,h=190,280
    a(f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="10" fill="#2d6a4f" stroke="#1b4332" stroke-width="3"/>')
    a(f'<rect x="{x0+55}" y="{y0+90}" width="80" height="110" rx="4" fill="#111"/>')
    t(x0+95,y0+150,"ULN2003",14,"middle","bold","#ddd")
    t(x0+w/2,y0+35,title,19,"middle","bold","#fff")
    t(x0+w/2,y0+58,sub,15,"middle",fill="#d8f3dc")
    pins={}
    px = x0+w if side=="right" else x0
    for i,n in enumerate(["IN1","IN2","IN3","IN4"]):
        y=y0+60+i*40+0; y=540+i*40
        a(f'<rect x="{px-8}" y="{y-8}" width="16" height="16" rx="3" fill="{SIG[i]}" stroke="#1b4332"/>')
        t(px-16 if side=="right" else px+16,y+5,n,15,"end" if side=="right" else "start","bold","#fff")
        pins[n]=(px,y)
    for j,(n,c) in enumerate([("+",RED),("−",BLK)]):
        x=x0+60+j*70
        a(f'<rect x="{x-8}" y="{y0+h-8}" width="16" height="16" rx="3" fill="{c}" stroke="#1b4332"/>')
        t(x,y0+h-18,n,22,"middle","bold","#fff")
        pins[n]=(x,y0+h)
    return pins
th=uln(280,480,"Theta motor","(rotation, X)","right")
rh=uln(1230,480,"Rho motor","(in / out, Y)","left")

def motor(cx,cy,ux,label):
    line([(cx,cy),(ux,cy)],"#666",10)
    for i,c in enumerate(["#3a86ff","#ff66c4","#e9c46a","#f77f00","#d62828"]):
        line([(cx,cy-16+i*8),(ux,cy-16+i*8)],c,3)
    a(f'<circle cx="{cx}" cy="{cy}" r="62" fill="#4d7ebf" stroke="#2a4d7a" stroke-width="3"/>')
    a(f'<circle cx="{cx}" cy="{cy}" r="16" fill="#ddd" stroke="#888" stroke-width="2"/>')
    t(cx,cy+92,"28BYJ-48",16,"middle","bold")
    t(cx,cy+112,label,14,"middle",fill="#555")
motor(165,640,280,"plug into ULN socket")
motor(1545,640,1420,"plug into ULN socket")

# signal wires theta: IN1->14, IN2->12, IN3->26, IN4->27
cols=[520,545,570,595]
for i,(n,g) in enumerate(zip(["IN1","IN2","IN3","IN4"],["14","12","26","27"])):
    x,y=th[n]; line([(x,y),(cols[i],y),(cols[i],L[g]),(bx0-9,L[g])],SIG[i],4)
cols=[1180,1155,1130,1105]
for i,(n,g) in enumerate(zip(["IN1","IN2","IN3","IN4"],["16","17","18","19"])):
    x,y=rh[n]; line([(x,y),(cols[i],y),(cols[i],R[g]),(bx1+9,R[g])],SIG[i],4)

# LED strip
sx0,sx1,sy0,sy1=150,560,175,235
a(f'<rect x="{sx0}" y="{sy0}" width="{sx1-sx0}" height="{sy1-sy0}" rx="6" fill="#f4f1de" stroke="#b5a98a" stroke-width="2"/>')
for k in range(8):
    x=sx0+45+k*48
    a(f'<rect x="{x}" y="{sy0+14}" width="30" height="30" rx="4" fill="#fff" stroke="#999"/>')
    a(f'<circle cx="{x+15}" cy="{sy0+29}" r="8" fill="{["#ff595e","#ffca3a","#8ac926","#1982c4","#6a4c93","#ff595e","#ffca3a","#8ac926"][k]}"/>')
t(sx0+205,sy1+28,"LED strip (optional)  WS2812B or SK6812 RGBW, 5 V",16,"middle","bold")
t(sx0+205,sy1+48,"wire the DIN end (input arrow on the strip), not the DOUT end",13,"middle",fill="#555")
pads=[("+5V",RED,sy0+12),("DIN",LED,sy0+30),("GND",BLK,sy0+48)]
for n,c,y in pads:
    a(f'<rect x="{sx0-14}" y="{y-6}" width="14" height="12" fill="{c}"/>')
    t(sx0+6,y+5,n,11,fill="#333",weight="bold")
# DIN route above strip -> GPIO32
y=sy0+30
line([(sx0-14,y),(110,y),(110,140),(610,140),(610,L["32"]),(bx0-9,L["32"])],LED,4)
a(f'<rect x="{130}" y="{128}" width="104" height="24" rx="4" fill="#fff" stroke="{LED}" stroke-width="2"/>')
t(182,145,"330 Ω (opt.)",13,"middle",fill=LED,weight="bold")
t(618,L["32"]-14,"",12)
# bus
RB,BB=1010,1035
line([(30,RB),(1500,RB)],RED,6); line([(84,BB),(1480,BB)],BLK,6)
# LED power down left edge
line([(sx0-14,sy0+12),(30,sy0+12),(30,RB)],RED,4); dot(30,RB,RED)
line([(sx0-14,sy0+48),(84,sy0+48),(84,BB)],BLK,4); dot(84,BB,BLK)
line([(30,330),(48,330)],"#264653",3); line([(66,330),(84,330)],"#264653",3)
a(f'<rect x="48" y="312" width="18" height="36" rx="3" fill="#264653"/>')
dot(30,330,RED); dot(84,330,BLK)
t(39,322,"+",14,"middle",fill=RED,weight="bold")
t(76,322,"−",14,"middle",fill=BLK,weight="bold")
t(57,372,"1000 µF",12,"middle",fill="#264653",weight="bold")
t(57,388,"(opt.)",12,"middle",fill="#264653")
# ULN power
for p in (th,rh):
    x,y=p["+"]; line([(x,y),(x,RB)],RED,4); dot(x,RB,RED)
    x,y=p["−"]; line([(x,y),(x,BB)],BLK,4); dot(x,BB,BLK)
# ESP32 power
line([(bx0-9,L["5V"]),(632,L["5V"]),(632,RB)],RED,4); dot(632,RB,RED)
gy=200+13*40
line([(bx0-9,gy),(618,gy),(618,BB)],BLK,4); dot(618,BB,BLK)
# supply
a(f'<rect x="640" y="1095" width="320" height="80" rx="10" fill="#343a40"/>')
t(800,1132,"5 V power supply",20,"middle","bold","#fff")
t(800,1156,"regulated; 4 A for up to 30 LEDs",14,"middle",fill="#ced4da")
line([(740,1095),(740,RB)],RED,6); dot(740,RB,RED)
line([(860,1095),(860,BB)],BLK,6); dot(860,BB,BLK)
t(1510,RB+6,"5 V",16,weight="bold",fill=RED); t(1490,BB+6,"GND (all grounds joined)",16,weight="bold",fill=BLK)
# notes
notes=[
 "• Theta ULN2003: IN1→GPIO14, IN2→GPIO12, IN3→GPIO26, IN4→GPIO27.   Rho ULN2003: IN1→GPIO16, IN2→GPIO17, IN3→GPIO18, IN4→GPIO19.",
 "• LED data → GPIO32. Power the strip from the 5 V supply, never from the ESP32's 3V3 pin. Join the strip's GND to the ESP32's GND.",
 "• RGBW strip (SK6812): set the color order to GRBW in the app (Settings › LED strip), and set the LED count there too.",
 "• Optional: 330 Ω resistor in the data line at the strip; 1000 µF capacitor (10 V or more, + to 5 V) across the strip's input.",
 "• If the strip flickers or shows wrong colors, add a 74AHCT125 level shifter, powered from 5 V, between GPIO32 and DIN.",
 "• Supply: allow ~60 mA per RGB LED or ~80 mA per RGBW LED at full white, plus 1 A for the ESP32 and motors.",
 "• Never power the ESP32 from USB and the 5 V supply at once: disconnect the supply's wire to the 5V pin before plugging in USB.",
 "• GPIO12 is a boot-mode pin: the ULN2003 input is fine there, but don't add a pull-up to it.",
]
for i,n in enumerate(notes): t(60,1222+i*22,n,15,fill="#333")
a('</svg>')
open(sys.argv[1],"w",encoding="utf-8").write("\n".join(o))

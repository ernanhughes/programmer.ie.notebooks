import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from style import *
from titlefix import head
OUT = os.path.join(os.path.dirname(__file__), "..", "..", "static", "images", "post", "cryptography-now-an-open-door")
def write(name, s): open(os.path.join(OUT, name), "w", encoding="utf-8").write(s); print("wrote", name)
FIG={}

def f02():
    b=[head("The telephone that was already tracked","Running the service produces location information",tsize=23)]
    y=132
    b.append(box(44,y,104,140,fill=WHITE,stroke=INK,sw=2,rx=14))
    b.append(box(62,y+16,68,96,fill=INDIGO_F,stroke=INDIGO,sw=2,rx=6))
    b.append(tx(96,y+132,"handset",cls="sm",anchor="middle",size=17))
    b.append(box(206,y,120,140,fill=TEAL_F,stroke=TEAL,sw=2.5,rx=12))
    b.append(f'<path d="M248,{y+34} l18,66 h-36 z" fill="none" stroke="{TEAL}" stroke-width="3"/>')
    b.append(tx(266,y+132,"serving cell",cls="sm",anchor="middle",size=16))
    b.append(box(384,y,96,140,fill=INDIGO_F,stroke=INDIGO,sw=2.5,rx=12))
    b.append(tx(432,y+66,"network",cls="sm",anchor="middle",size=17))
    b.append(tx(432,y+90,"core",cls="sm",anchor="middle",size=17))
    b.append(box(520,y,96,140,fill=WHITE,stroke=INK,sw=2,rx=12))
    b.append(tx(568,y+62,"operator",cls="sm",anchor="middle",size=16))
    b.append(tx(568,y+86,"records",cls="sm",anchor="middle",size=16))
    b.append(path(f"M148,{y+70} h54",stroke=INK,sw=3,marker="ink"))
    b.append(path(f"M326,{y+70} h54",stroke=INK,sw=3,marker="ink"))
    b.append(path(f"M480,{y+70} h36",stroke=INK,sw=3,marker="ink"))
    b.append(tx(266,y+168,"approximate area,",cls="n",anchor="middle",fill=TEAL,size=16))
    b.append(tx(266,y+188,"not GPS coordinates",cls="n",anchor="middle",fill=TEAL,size=16))
    b.append(tx(568,y+168,"access needs",cls="n",anchor="middle",fill=MUTED,size=16))
    b.append(tx(568,y+188,"authorisation",cls="n",anchor="middle",fill=MUTED,size=16))
    b.append(box(40,y+210,576,66,fill=WHITE,stroke=INK,sw=2,rx=10))
    b.append(tx(328,y+236,"The network must know roughly where a connected phone is",cls="sm",anchor="middle",size=17))
    b.append(tx(328,y+258,"to deliver a call. Exact coordinates need the handset to report them.",cls="sm",anchor="middle",size=17))
    return svg(640,y+300,"f02","The telephone that was already tracked",
        "A handset connects to a serving cell, then the network core, then operator records. Notes mark that the serving cell gives an approximate area not GPS coordinates, and that access needs authorisation. A banner explains the network must know roughly where a connected phone is to deliver a call, and exact coordinates need the handset to report them.","\n".join(b))
FIG["02-telephone-network.svg"]=f02

def f04():
    b=[head("A recurring gap between knowledge and belief","Four kinds of event, not one accusation",tsize=22)]
    cats=[("Deliberate weakening",ROSE),("Classified capability",INDIGO),("Publicly exposed",AMBER),("Independent correction",GREEN)]
    L,R=196,600; y0=150; rowh=56
    for i,(name,col) in enumerate(cats):
        y=y0+i*rowh
        b.append(f'<line x1="{L}" y1="{y}" x2="{R}" y2="{y}" stroke="{CARDLINE}" stroke-width="2"/>')
        b.append(tx(40,y+5,name,cls="sm",fill=col,size=16))
    def X(yr): return L+(R-L)*(yr-1930)/(2026-1930)
    for yr in [1940,1970,2000,2026]:
        b.append(tx(X(yr),y0+4*rowh-6,str(yr),cls="n",anchor="middle",fill=MUTED,size=16))
    # (year,row,label,end,label_above)
    ev=[(1940,1,"Enigma",1974,True),(1970,1,"GCHQ PK",1997,False),
        (1970,0,"Crypto AG",2020,True),(1994,0,"Export",None,False),(2007,0,"Dual_EC",2014,True),
        (2021,2,"GEA-1",None,True),(2023,2,"TETRA",None,False),
        (2022,3,"SIKE",None,True),(2026,3,"AI seeds",None,False)]
    for yr,row,lab,end,above in ev:
        col=cats[row][1]; y=y0+row*rowh; x=X(yr)
        if end:
            x2=X(end)
            b.append(f'<line x1="{x}" y1="{y}" x2="{x2}" y2="{y}" stroke="{col}" stroke-width="3" stroke-dasharray="2 5"/>')
            b.append(f'<circle cx="{x}" cy="{y}" r="6" fill="{col}"/>')
            b.append(f'<circle cx="{x2}" cy="{y}" r="6" fill="{WHITE}" stroke="{col}" stroke-width="3"/>')
            lx=(x+x2)/2
        else:
            b.append(f'<circle cx="{x}" cy="{y}" r="6" fill="{col}"/>'); lx=x
        dy=-14 if above else 26
        b.append(tx(lx,y+dy,lab,cls="n",anchor="middle",fill=INK,size=15))
    b.append(tx(196,y0+4*rowh+22,"Filled dot: known early.  Hollow dot: public.  Dotted line: the interval.",cls="n",fill=MUTED,size=15))
    return svg(640,y0+4*rowh+46,"f04","A recurring gap between knowledge and belief",
        "A timeline from 1930 to 2026 with four rows: deliberate weakening, classified capability, publicly exposed and independent correction. Events are dots; where the interval between private knowledge and public disclosure is known, a dotted line joins a filled dot to a hollow dot. Enigma, Crypto AG, the classified public-key research and Dual_EC show intervals; GEA-1, TETRA, SIKE and the 2026 seed work are independent findings.","\n".join(b))
FIG["04-historical-knowledge-gap.svg"]=f04

def f05():
    b=[head("Guidance moved early, the public late","Elliptic-curve guidance and AI results, 2015 to 2026",tsize=23,ssize=17)]
    L,R=200,596; y0=150
    lanes=[("Public / NIST",MUTED),("National security",INDIGO),("AI results",INK),("Cryptographers",AMBER)]
    def X(i): return L+(R-L)*i/11
    for i,(name,col) in enumerate(lanes):
        y=y0+i*56
        b.append(f'<line x1="{L}" y1="{y}" x2="{R}" y2="{y}" stroke="{CARDLINE}" stroke-width="2"/>')
        b.append(tx(40,y+5,name,cls="sm",fill=col,size=16))
    pts=[(0,0,MUTED),(3,0,MUTED),(8,0,MUTED),(1,1,INDIGO),(11,1,INDIGO),(7,2,INK),(9,2,INK),(10,2,INK),(1,3,AMBER),(11,3,AMBER)]
    for i,row,col in pts:
        b.append(f'<circle cx="{X(i):.0f}" cy="{y0+row*56}" r="6" fill="{col}"/>')
    b.append(f'<path d="M{X(1):.0f},{y0+56} C{X(4):.0f},{y0+118} {X(8):.0f},{y0+118} {X(10):.0f},{y0+116}" fill="none" stroke="{ROSE}" stroke-width="2.5" stroke-dasharray="7 6"/>')
    b.append(tx(X(5.2),y0+150,"hypothesised link, not proven",cls="n",anchor="middle",fill=ROSE,size=15))
    b.append(tx(X(1),y0+56-14,"2015 CNSA drops P-256",cls="n",anchor="middle",fill=INDIGO,size=15))
    b.append(tx(X(8),y0+2*56-14,"Jul 2026 HAWK, AES",cls="n",anchor="middle",fill=INK,size=15))
    b.append(tx(X(11),y0+56+22,"2 Dec: migrate now",cls="n",anchor="end",fill=INDIGO,size=15))
    b.append(tx(X(1),y0+3*56-14,"2015 Riddle paper",cls="n",anchor="middle",fill=AMBER,size=15))
    for yr,i in [("2015",0),("2026",11)]:
        b.append(tx(X(i),y0+3*56+24,yr,cls="n",anchor="middle",fill=MUTED,size=16))
    return svg(640,y0+3*56+48,"f05","Guidance moved early, the public late",
        "Four lanes from 2015 to 2026: public and NIST guidance, national-security guidance, AI results and cryptographer concern. National-security guidance drops 256-bit curves in 2015 while public defaults persist for years; AI results appear in 2026; a dashed line marks a hypothesised, unproven link between the 2015 move and the 2026 findings.","\n".join(b))
FIG["05-elliptic-curve-chronology.svg"]=f05

def f09():
    b=[head("What a hybrid handshake changes","Two key shares, one shared secret")]
    b.append(box(40,118,140,66,fill=WHITE,stroke=INK,sw=2,rx=10))
    b.append(tx(110,158,"Client",cls="lb",anchor="middle"))
    b.append(box(460,118,140,66,fill=WHITE,stroke=INK,sw=2,rx=10))
    b.append(tx(530,158,"Server",cls="lb",anchor="middle"))
    b.append(box(214,112,212,40,fill=INDIGO_F,stroke=INDIGO,sw=2,rx=8))
    b.append(tx(320,138,"X25519   32 bytes",cls="sm",anchor="middle",fill=INDIGO,size=18))
    b.append(box(214,158,212,40,fill=TEAL_F,stroke=TEAL,sw=2,rx=8))
    b.append(tx(320,184,"ML-KEM-768   1,184 bytes",cls="sm",anchor="middle",fill=TEAL,size=18))
    b.append(path("M180,151 h30",stroke=INK,sw=2.5,marker="ink"))
    b.append(path("M430,151 h26",stroke=INK,sw=2.5,marker="ink"))
    b.append(box(220,236,200,56,fill=GREEN_F,stroke=GREEN,sw=2.5,rx=10))
    b.append(tx(320,262,"Combined key",cls="lb",anchor="middle",fill=GREEN,size=20))
    b.append(tx(320,284,"secure if either part holds",cls="sm",anchor="middle",size=16))
    b.append(path("M300,204 v28",stroke=INDIGO,sw=2.5,marker="green"))
    b.append(path("M340,204 v28",stroke=TEAL,sw=2.5,marker="green"))
    b.append(box(40,318,560,44,fill=WHITE,stroke=MUTED,sw=2,rx=10,dash="6 6"))
    b.append(tx(320,345,"Authentication is negotiated separately",cls="sm",anchor="middle",size=18))
    b.append(tx(320,388,"Client key share grows from 32 to 1,216 bytes.",cls="n",anchor="middle",size=17))
    b.append(tx(320,410,"The classical part still carries the handshake if the lattice part fails.",cls="n",anchor="middle",size=17))
    return svg(640,436,"f09","What a hybrid handshake changes",
        "A client and server exchange two key-share contributions, X25519 at 32 bytes and ML-KEM-768 at 1,184 bytes, combined into one shared key that is secure if either part holds. Authentication is shown as negotiated separately. Notes state the client key share grows from 32 to 1,216 bytes and the classical part still carries the handshake if the lattice part fails.","\n".join(b))
FIG["09-hybrid-tls.svg"]=f09

def f12():
    b=[head("Testing whether the tests can fail","A deliberate defect the suite should catch",tsize=24)]
    b.append(box(40,118,170,66,fill=WHITE,stroke=INK,sw=2,rx=10))
    b.append(tx(125,150,"Correct code",cls="lb",anchor="middle",size=19))
    b.append(tx(125,174,"35 valid cases pass",cls="sm",anchor="middle",size=16))
    b.append(box(40,202,170,66,fill=ROSE_F,stroke=ROSE,sw=2.5,rx=10))
    b.append(tx(125,234,"8 mutations",cls="lb",anchor="middle",fill=ROSE,size=19))
    b.append(tx(125,258,"one change each",cls="sm",anchor="middle",size=16))
    b.append(box(252,138,140,128,fill=INDIGO_F,stroke=INDIGO,sw=2.5,rx=12))
    b.append(tx(322,192,"Test suite",cls="lb",anchor="middle",fill=INDIGO,size=19))
    b.append(tx(322,218,"RFC vectors +",cls="sm",anchor="middle",size=16))
    b.append(tx(322,240,"4 rejections",cls="sm",anchor="middle",size=16))
    b.append(path("M210,150 C232,150 232,180 250,190",stroke=INK,sw=2.5,marker="ink"))
    b.append(path("M210,236 C232,236 232,216 250,210",stroke=ROSE,sw=2.5,marker="indigo"))
    b.append(box(432,138,168,58,fill=GREEN_F,stroke=GREEN,sw=2.5,rx=10))
    b.append(tx(516,168,"7 detected",cls="lb",anchor="middle",fill=GREEN,size=19))
    b.append(tx(516,188,"caught by a test",cls="sm",anchor="middle",size=16))
    b.append(box(432,208,168,58,fill=WHITE,stroke=MUTED,sw=2,rx=10))
    b.append(tx(516,238,"1 equivalent",cls="lb",anchor="middle",fill=MUTED,size=19))
    b.append(tx(516,258,"same behaviour",cls="sm",anchor="middle",size=16))
    b.append(path("M392,180 h38",stroke=GREEN,sw=2.5,marker="green"))
    b.append(path("M392,236 h38",stroke=MUTED,sw=2.5,marker="muted"))
    b.append(box(40,296,560,58,fill=WHITE,stroke=INK,sw=2,rx=10))
    b.append(tx(320,322,"The equivalent mutation changes the code without changing behaviour,",cls="sm",anchor="middle",size=17))
    b.append(tx(320,344,"so it is not a missed defect. A pass covers only the exercised inputs.",cls="sm",anchor="middle",size=17))
    return svg(640,378,"f12","Testing whether the tests can fail",
        "Correct code passing 35 valid cases, and 8 one-change mutations, both fed to a test suite built from RFC vectors and four rejection cases. Seven non-equivalent mutations are detected; one equivalent mutation produces the same behaviour and is not counted as a missed defect.","\n".join(b))
FIG["12-mutation-testing.svg"]=f12

for name,fn in FIG.items(): write(name, fn())
print("ok3")

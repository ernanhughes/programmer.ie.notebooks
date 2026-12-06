import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from style import *
from titlefix import head
OUT = os.path.join(os.path.dirname(__file__), "..", "..", "static", "images", "post", "cryptography-now-an-open-door")
def write(name, s): open(os.path.join(OUT, name), "w", encoding="utf-8").write(s); print("wrote", name)

# Fig 4 — interval labels at the filled dot, staggered; spaced right-hand stack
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
    # (year,row,label,end,label_above,label_at='start'|'mid')
    ev=[(1940,1,"Enigma",1974,True,'start'),(1970,1,"GCHQ PK",1997,False,'start'),
        (1970,0,"Crypto AG",2020,True,'start'),(1994,0,"Export",None,False,'mid'),(2007,0,"Dual_EC",2014,True,'start'),
        (2021,2,"GEA-1",None,True,'mid'),(2023,2,"TETRA",None,False,'mid'),
        (2022,3,"SIKE",None,True,'mid'),(2026,3,"AI seeds",None,False,'mid')]
    for yr,row,lab,end,above,at in ev:
        col=cats[row][1]; y=y0+row*rowh; x=X(yr)
        if end:
            x2=X(end)
            b.append(f'<line x1="{x}" y1="{y}" x2="{x2}" y2="{y}" stroke="{col}" stroke-width="3" stroke-dasharray="2 5"/>')
            b.append(f'<circle cx="{x}" cy="{y}" r="6" fill="{col}"/>')
            b.append(f'<circle cx="{x2}" cy="{y}" r="6" fill="{WHITE}" stroke="{col}" stroke-width="3"/>')
        else:
            b.append(f'<circle cx="{x}" cy="{y}" r="6" fill="{col}"/>')
        lx = x if at=='start' else (x if not end else (x+X(end))/2)
        dy=-14 if above else 26
        b.append(tx(lx,y+dy,lab,cls="n",anchor="middle",fill=INK,size=15))
    b.append(tx(196,y0+4*rowh+22,"Filled: known early  ·  hollow: public  ·  dotted: the gap",cls="n",fill=MUTED,size=15))
    return svg(640,y0+4*rowh+46,"f04","A recurring gap between knowledge and belief",
        "A timeline from 1930 to 2026 with four rows: deliberate weakening, classified capability, publicly exposed and independent correction. Events are dots; where the interval between private knowledge and public disclosure is known, a dotted line joins a filled dot to a hollow dot. Enigma, Crypto AG, the classified public-key research and Dual_EC show intervals; GEA-1, TETRA, SIKE and the 2026 seed work are independent findings.","\n".join(b))
write("04-historical-knowledge-gap.svg", f04())

# Fig 5 — move hypothesis label clear of the Riddle label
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
    b.append(tx(X(7),y0+140,"hypothesised link, not proven",cls="n",anchor="middle",fill=ROSE,size=15))
    b.append(tx(X(1),y0+56-14,"2015 CNSA drops P-256",cls="n",anchor="middle",fill=INDIGO,size=15))
    b.append(tx(X(8),y0+2*56-14,"Jul 2026 HAWK, AES",cls="n",anchor="middle",fill=INK,size=15))
    b.append(tx(X(11),y0+56+22,"2 Dec: migrate now",cls="n",anchor="end",fill=INDIGO,size=15))
    b.append(tx(X(1),y0+3*56-14,"2015 Riddle paper",cls="n",anchor="middle",fill=AMBER,size=15))
    for yr,i in [("2015",0),("2026",11)]:
        b.append(tx(X(i),y0+3*56+26,yr,cls="n",anchor="middle",fill=MUTED,size=16))
    return svg(640,y0+3*56+50,"f05","Guidance moved early, the public late",
        "Four lanes from 2015 to 2026: public and NIST guidance, national-security guidance, AI results and cryptographer concern. National-security guidance drops 256-bit curves in 2015 while public defaults persist for years; AI results appear in 2026; a dashed line marks a hypothesised, unproven link between the 2015 move and the 2026 findings.","\n".join(b))
write("05-elliptic-curve-chronology.svg", f05())
print("fixed 04,05")

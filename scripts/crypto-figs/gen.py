import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from style import *
from titlefix import head
OUT = os.path.join(os.path.dirname(__file__), "..", "..", "static", "images", "post", "cryptography-now-an-open-door")
def write(name, s): open(os.path.join(OUT, name), "w", encoding="utf-8").write(s); print("wrote", name)
FIG={}

def f01():
    b=[head("The door we thought was closed","Two views of one security mechanism")]
    # Panel A
    b.append(box(24,104,592,150,fill=WHITE,stroke=CARDLINE,sw=2,rx=14))
    b.append(tx(48,140,"What the user sees",cls="lb",fill=INDIGO,size=21))
    b.append(tx(48,182,"A barrier that looks closed.",cls="l",size=21))
    b.append(tx(48,214,"Checking it costs more time and skill",cls="sm",size=18))
    b.append(tx(48,238,"than most of us have.",cls="sm",size=18))
    # closed padlock icon right
    b.append(box(500,124,92,110,fill=INDIGO_F,stroke=INDIGO,sw=3,rx=10))
    b.append(f'<path d="M528,170 v-10 a18,18 0 0 1 36,0 v10" fill="none" stroke="{INDIGO}" stroke-width="4"/>')
    b.append(box(524,170,44,40,fill=INDIGO,stroke=INDIGO,sw=2,rx=6))
    # Panel B
    b.append(box(24,272,592,160,fill=WHITE,stroke=CARDLINE,sw=2,rx=14))
    b.append(tx(48,308,"What a privileged holder sees",cls="lb",fill=ROSE,size=21))
    b.append(tx(48,350,"The same barrier, with a path through",cls="l",size=21))
    b.append(tx(48,382,"it that others do not know exists.",cls="l",size=21))
    # barrier with a path straight through (self-contained on the right)
    b.append(box(500,292,92,120,fill=INDIGO_F,stroke=INDIGO,sw=3,rx=10))
    b.append(path("M496,352 h100",stroke=ROSE,sw=3.5,marker="rose",dash="8 6"))
    b.append(tx(546,428,"known path",cls="n",anchor="middle",fill=ROSE,size=17))
    return svg(640,456,"f01","The door we thought was closed",
        "Two stacked panels of one security mechanism. Above, the public view: a barrier that looks closed, shown with a closed padlock. Below, the privileged view: the same barrier with a dashed path straight through it, labelled known path.","\n".join(b))
FIG["01-open-door.svg"]=f01

def f03():
    b=[head("Structure versus search","The size of the space is not the cost of the answer")]
    def grid(ox,oy,groups=False):
        out=[]
        for r in range(5):
            for c in range(8):
                x=ox+c*30; y=oy+r*28
                col=(TEAL if c%4==0 else "#d7d3c8") if groups else MUTED
                out.append(f'<circle cx="{x}" cy="{y}" r="6" fill="{col}"/>')
        return "\n".join(out)
    b.append(box(24,104,290,286,fill=WHITE,stroke=CARDLINE,sw=2,rx=14))
    b.append(tx(44,138,"Examine every case",cls="lb",fill=MUTED,size=20))
    b.append(grid(64,168))
    b.append(path("M48,322 C44,342 290,342 288,328",stroke=MUTED,sw=2.5,marker="muted"))
    b.append(tx(169,372,"work grows with the space",cls="sm",anchor="middle",size=17))
    b.append(box(326,104,290,286,fill=WHITE,stroke=CARDLINE,sw=2,rx=14))
    b.append(tx(346,138,"Use the relationships",cls="lb",fill=TEAL,size=20))
    b.append(grid(366,168,groups=True))
    for gx in range(2):
        x=366+gx*120
        b.append(f'<rect x="{x-11}" y="156" width="114" height="128" rx="12" fill="none" stroke="{TEAL}" stroke-width="2" stroke-dasharray="5 5"/>')
    b.append(tx(471,372,"only a few representatives",cls="sm",anchor="middle",fill=TEAL,size=17))
    b.append(tx(320,420,"Enigma shrank a vast keyspace by ruling out equivalent",cls="n",anchor="middle",size=18))
    b.append(tx(320,444,"and impossible cases, not by trying each one.",cls="n",anchor="middle",size=18))
    return svg(640,470,"f03","Structure versus search",
        "Two panels, each a grid of forty dots. Left, examine every case: all dots are equal and work grows with the whole space. Right, use the relationships: dots fall into dashed groups and only a few representatives are highlighted, so far less work is needed. Enigma shrank a vast keyspace by ruling out equivalent and impossible cases.","\n".join(b))
FIG["03-structure-versus-search.svg"]=f03

def f06():
    rows=[("1  Mathematical foundations","Proofs, assumptions, complexity",INDIGO,INDIGO_F),
          ("2  Algorithmic construction","Security models and reductions",INDIGO,INDIGO_F),
          ("3  Parameter selection","Transparent, accountable constants",TEAL,TEAL_F),
          ("4  Implementation correctness","Known-answer vectors, verified code",TEAL,TEAL_F),
          ("5  Protocol composition","Formal models, interoperability tests",AMBER,AMBER_F),
          ("6  Operational deployment","What production actually negotiates",AMBER,AMBER_F),
          ("7  Institutional governance","Ownership, transparency, accountability",ROSE,ROSE_F)]
    b=[head("Seven layers of assurance","Evidence at one layer does not establish the others")]
    y=108
    for name,ev,st,fl in rows:
        b.append(box(40,y,560,70,fill=fl,stroke=st,sw=3,rx=10))
        b.append(tx(64,y+32,name,cls="lb",fill=st,size=20))
        b.append(tx(64,y+58,ev,cls="sm",size=17))
        y+=82
    return svg(640,y+20,"f06","Seven layers of cryptographic assurance",
        "A stack of seven labelled bars from mathematical foundations at the top to institutional governance at the bottom, each with an example of the evidence that applies to it. A note states that evidence at one layer does not establish the others.","\n".join(b))
FIG["06-cryptographic-assurance.svg"]=f06

def f07():
    b=[head("The four costs of knowing","How much AI lowers each (conceptual, not measured)")]
    items=[("Understanding",150,TEAL,"teal","much lower"),
           ("Discovery",140,TEAL,"teal","lower, at a cost"),
           ("Verification",60,AMBER,"amber","little changed"),
           ("Independence",34,ROSE,"rose","can rise")]
    x=86
    for name,drop,col,mk,note in items:
        b.append(box(x,150,100,210,fill=WHITE,stroke=CARDLINE,sw=2,rx=8))
        b.append(box(x,150+drop,100,210-drop,fill=col,stroke=col,sw=1,rx=8))
        b.append(path(f"M{x+50},158 v{drop-14}",stroke=col,sw=3,marker=mk))
        b.append(tx(x+50,386,name,cls="sm",anchor="middle",size=17))
        b.append(tx(x+50,410,note,cls="n",anchor="middle",fill=col,size=16))
        x+=132
    b.append(tx(44,134,"cost",cls="sm",size=17))
    b.append(tx(600,134,"before AI = full bar",cls="n",anchor="end",size=16))
    return svg(640,448,"f07","The four costs of knowing",
        "Four vertical bars: understanding, discovery, verification and independence. A coloured arrow down each bar shows how much AI lowers that cost. Understanding and discovery fall a lot; verification changes little; independence can rise. Labelled conceptual, not measured.","\n".join(b))
FIG["07-costs-of-knowing.svg"]=f07

for name,fn in FIG.items(): write(name, fn())
print("ok1")

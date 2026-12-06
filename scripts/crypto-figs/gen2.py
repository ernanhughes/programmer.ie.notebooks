import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from style import *
from titlefix import head
OUT = os.path.join(os.path.dirname(__file__), "..", "..", "static", "images", "post", "cryptography-now-an-open-door")
def write(name, s): open(os.path.join(OUT, name), "w", encoding="utf-8").write(s); print("wrote", name)
FIG={}

def f10():
    b=[head("The reconstruction of the walls","The incentive outlives its old mechanism")]
    colw=170; xs=[40,235,430]
    b.append(tx(xs[0]+colw/2,124,"Old barriers",cls="lb",anchor="middle",fill=MUTED,size=20))
    for i,t in enumerate(["Scarce expertise","Restricted access","Costly to check"]):
        b.append(box(xs[0],142+i*68,colw,56,fill="#e9e6df",stroke=MUTED,sw=2,rx=8))
        b.append(tx(xs[0]+colw/2,176+i*68,t,cls="sm",anchor="middle",size=17))
    b.append(tx(xs[1]+colw/2,124,"AI lowers them",cls="lb",anchor="middle",fill=TEAL,size=20))
    b.append(box(xs[1],142,colw,192,fill=TEAL_F,stroke=TEAL,sw=2,rx=8))
    for i,t in enumerate(["Read, reconstruct,","test and verify,","at lower cost"]):
        b.append(tx(xs[1]+colw/2,214+i*30,t,cls="sm",anchor="middle",size=17))
    b.append(path(f"M{xs[0]+colw+4},238 h{xs[1]-xs[0]-colw-8}",stroke=TEAL,sw=3,marker="teal"))
    b.append(path(f"M{xs[1]+colw+4},238 h{xs[2]-xs[1]-colw-8}",stroke=INK,sw=3,marker="ink"))
    b.append(tx(xs[2]+colw/2,124,"New barriers",cls="lb",anchor="middle",fill=ROSE,size=20))
    new=[("Unreleased models",False),("Restricted findings",False),("Proprietary compute",True)]
    for i,(t,pred) in enumerate(new):
        dash="7 6" if pred else None
        b.append(box(xs[2],142+i*68,colw,56,fill=ROSE_F,stroke=ROSE,sw=2.5,rx=8,dash=dash))
        b.append(tx(xs[2]+colw/2,176+i*68,t,cls="sm",anchor="middle",size=17))
    b.append(tx(320,372,"solid: documented    dashed: predicted",cls="n",anchor="middle",fill=MUTED,size=16))
    b.append(box(40,392,560,50,fill=WHITE,stroke=INK,sw=2,rx=10))
    b.append(tx(320,423,"The advantage finds a new form when the old one fails.",cls="lb",anchor="middle",size=19))
    return svg(640,466,"f10","The reconstruction of the walls",
        "Three columns. Old barriers: scarce expertise, restricted access, costly to check. A middle column shows AI lowering them. New barriers: unreleased models, restricted findings and, dashed as a prediction, proprietary compute. A banner reads: the advantage finds a new form when the old one fails.","\n".join(b))
FIG["10-reconstruction-of-walls.svg"]=f10

def f11():
    b=[head("An independent research lab","Intelligence proposes; instruments decide")]
    b.append(box(40,104,168,60,fill=WHITE,stroke=INK,sw=2,rx=10))
    b.append(tx(124,141,"Researcher",cls="lb",anchor="middle",size=20))
    b.append(box(246,104,180,60,fill=INDIGO_F,stroke=INDIGO,sw=2.5,rx=10))
    b.append(tx(336,130,"Research harness",cls="lb",anchor="middle",fill=INDIGO,size=19))
    b.append(tx(336,152,"budget, criteria",cls="sm",anchor="middle",size=16))
    b.append(box(462,104,138,60,fill=INDIGO_F,stroke=INDIGO,sw=2.5,rx=10))
    b.append(tx(531,130,"Strongest AI",cls="lb",anchor="middle",fill=INDIGO,size=19))
    b.append(tx(531,152,"proposes",cls="sm",anchor="middle",size=16))
    b.append(path("M208,134 h34",stroke=INK,sw=3,marker="ink"))
    b.append(path("M426,134 h32",stroke=INK,sw=3,marker="ink"))
    b.append(box(40,196,350,236,fill=WHITE,stroke=TEAL,sw=2.5,rx=12))
    b.append(tx(60,226,"In the downloadable lab",cls="lb",fill=TEAL,size=19))
    envs=["Public specifications","Python and maths tools","Reference implementations","Published test vectors","Mutation testing","Lean proof checking"]
    for i,t in enumerate(envs):
        y=262+i*28
        b.append(f'<circle cx="66" cy="{y-5}" r="5" fill="{TEAL}"/>')
        b.append(tx(80,y,t,cls="sm",size=17))
    b.append(path("M336,164 C336,180 215,186 215,194",stroke=INDIGO,sw=3,marker="indigo"))
    b.append(box(430,196,170,104,fill=GREEN_F,stroke=GREEN,sw=2.5,rx=12))
    b.append(tx(515,234,"Verifier",cls="lb",anchor="middle",fill=GREEN,size=20))
    b.append(tx(515,262,"independent",cls="sm",anchor="middle",size=17))
    b.append(tx(515,286,"acceptance rules",cls="sm",anchor="middle",size=17))
    b.append(path("M390,250 h36",stroke=TEAL,sw=3,marker="teal"))
    b.append(box(430,330,170,82,fill=WHITE,stroke=INK,sw=2,rx=12))
    b.append(tx(515,364,"Evidence record",cls="lb",anchor="middle",size=19))
    b.append(tx(515,390,"inputs, outputs, proofs",cls="sm",anchor="middle",size=16))
    b.append(path("M515,300 v26",stroke=GREEN,sw=3,marker="green"))
    b.append(box(40,452,560,48,fill=WHITE,stroke=INK,sw=2,rx=10))
    b.append(tx(320,482,"The AI cannot quietly redefine what counts as correct.",cls="lb",anchor="middle",size=19))
    return svg(640,524,"f11","An independent research laboratory",
        "Architecture diagram. A researcher drives a research harness that holds the budget and acceptance criteria and calls the strongest available AI, which proposes results. A box labelled in the downloadable lab holds public specifications, maths tools, reference implementations, published test vectors, mutation testing and Lean proof checking. An independent verifier applies acceptance rules and writes an evidence record. A banner reads: the AI cannot quietly redefine what counts as correct.","\n".join(b))
FIG["11-ai-research-laboratory.svg"]=f11

def f15():
    import math
    b=[head("A continuously improving investigation","Validated results and failures both feed the next question")]
    cx,cy,r=320,280,140
    steps=[("Research",TEAL,"teal"),("Formulate",TEAL,"teal"),("Test",INDIGO,"indigo"),("Verify",GREEN,"green"),("Correct",AMBER,"amber"),("Record",MUTED,"muted")]
    n=len(steps); pts=[]
    for i,(name,col,mk) in enumerate(steps):
        ang=-math.pi/2 + i*2*math.pi/n
        pts.append((cx+r*math.cos(ang), cy+r*math.sin(ang), name, col, mk))
    for i in range(n):
        x1,y1,_,_,_=pts[i]; x2,y2,_,_,mk2=pts[(i+1)%n]
        mx,my=(x1+x2)/2,(y1+y2)/2
        b.append(path(f"M{x1:.0f},{y1:.0f} Q{(mx+(cx-mx)*0.16):.0f},{(my+(cy-my)*0.16):.0f} {x2:.0f},{y2:.0f}",stroke=MUTED,sw=2.5,marker="muted"))
    for x,y,name,col,mk in pts:
        b.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="42" fill="{WHITE}" stroke="{col}" stroke-width="3"/>')
        b.append(tx(x,y+6,name,cls="sm",anchor="middle",fill=col,size=17))
    b.append(box(cx-80,cy-24,160,48,fill=GREEN_F,stroke=GREEN,sw=2.5,rx=10))
    b.append(tx(cx,cy+5,"independent gate",cls="sm",anchor="middle",fill=GREEN,size=17))
    b.append(box(40,450,560,56,fill=WHITE,stroke=INK,sw=2,rx=10))
    b.append(tx(320,476,"A failed experiment is kept; it directs the next one.",cls="sm",anchor="middle",size=18))
    b.append(tx(320,498,"The process improves, not the model's weights.",cls="sm",anchor="middle",size=18))
    return svg(640,530,"f15","A continuously improving investigation",
        "A ring of six stages: research, formulate, test, verify, correct and record, with arrows running round the cycle and an independent verification gate in the centre. A note states that a failed experiment is kept and directs the next one, and that the process improves rather than the model's weights.","\n".join(b))
FIG["15-continuous-investigation.svg"]=f15

for name,fn in FIG.items(): write(name, fn())
print("ok2")

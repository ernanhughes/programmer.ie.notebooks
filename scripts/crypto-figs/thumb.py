import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from style import *
W,H=1600,900
b=[]
# background
b.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="{CARD}"/>')
b.append(f'<rect x="20" y="20" width="{W-40}" height="{H-40}" rx="28" fill="none" stroke="{CARDLINE}" stroke-width="3"/>')
# LEFT: rotor cipher machine — concentric rings (indigo)
cx,cy=360,450
for i,r in enumerate([190,150,110]):
    b.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{INDIGO}" stroke-width="{10-i*2}"/>')
# tick marks around outer ring (letters hinted)
for a in range(0,360,15):
    rad=math.radians(a); x1=cx+175*math.cos(rad); y1=cy+175*math.sin(rad); x2=cx+190*math.cos(rad); y2=cy+190*math.sin(rad)
    b.append(f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="{INDIGO}" stroke-width="4"/>')
b.append(f'<circle cx="{cx}" cy="{cy}" r="56" fill="{INDIGO_F}" stroke="{INDIGO}" stroke-width="6"/>')
# a mechanical base
b.append(f'<rect x="{cx-150}" y="{cy+210}" width="300" height="40" rx="12" fill="{INDIGO_F}" stroke="{INDIGO}" stroke-width="5"/>')
# CENTRE: a doorway/arch beginning to open, lattice inside
dx,dy,dw,dh=700,250,220,420
b.append(f'<path d="M{dx},{dy+dh} L{dx},{dy+70} Q{dx},{dy} {dx+dw/2},{dy} Q{dx+dw},{dy} {dx+dw},{dy+70} L{dx+dw},{dy+dh}" fill="{WHITE}" stroke="{INK}" stroke-width="7"/>')
# lattice grid inside
for gx in range(5):
    for gy in range(8):
        px=dx+30+gx*40; py=dy+70+gy*42
        b.append(f'<circle cx="{px}" cy="{py}" r="4.5" fill="{GRID}"/>')
# the door panel swung partly open (teal), light beam through
b.append(f'<path d="M{dx+dw},{dy+66} L{dx+dw+120},{dy+120} L{dx+dw+120},{dy+dh+40} L{dx+dw},{dy+dh}" fill="{TEAL_F}" stroke="{TEAL}" stroke-width="6"/>')
b.append(f'<path d="M{dx+dw/2},{dy+dh} L{dx+dw+230},{dy+dh+120} L{dx+dw+230},{dy+40} L{dx+dw/2},{dy+120} Z" fill="{LIGHT}" fill-opacity="0.45"/>')
# RIGHT: AI lens examining, path of dots beyond
ax,ay=1230,430
b.append(f'<rect x="{ax-90}" y="{ay-90}" width="180" height="180" rx="30" fill="{TEAL_F}" stroke="{TEAL}" stroke-width="7"/>')
b.append(f'<circle cx="{ax}" cy="{ay}" r="56" fill="{WHITE}" stroke="{TEAL}" stroke-width="7"/>')
b.append(f'<circle cx="{ax}" cy="{ay}" r="24" fill="{TEAL}"/>')
# path of dots leading beyond (to the right, into the open)
for i in range(5):
    px=ax+120+i*58; py=ay+10+ i*6
    r=10- i
    b.append(f'<circle cx="{px}" cy="{py}" r="{max(4,r)}" fill="{GREEN if i>2 else TEAL}"/>')
# connecting arrows left->door->ai, understated
b.append(f'<path d="M{cx+200},{cy-20} C560,400 600,380 {dx-16},{dy+160}" fill="none" stroke="{MUTED}" stroke-width="5" stroke-dasharray="3 10"/>')
svg_s=(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="th-t th-d">\n'
       f'<title id="th-t">Cryptography: Now an Open Door</title>\n'
       f'<desc id="th-d">A rotor cipher machine on the left, a doorway with a lattice grid inside beginning to open in the centre, and a computational lens on the right with a path of dots leading beyond the open door.</desc>\n'
       f'{STYLE}\n' + "\n".join(b) + "\n</svg>\n")
open(os.path.join(os.path.dirname(__file__),"_thumb.svg"),"w").write(svg_s)
import cairosvg
OUT=os.path.expanduser("~/mnt/programmer.ie/static/images/post/cryptography-now-an-open-door/cryptography-now-an-open-door.png")
cairosvg.svg2png(bytestring=svg_s.encode(),write_to=OUT,output_width=1600,output_height=900,background_color="white")
# inspection copy
cairosvg.svg2png(bytestring=svg_s.encode(),write_to=os.path.expanduser("~/mnt/programmer.ie/scripts/crypto-figs/_inspect/_thumb.png"),output_width=800,output_height=450,background_color="white")
print("thumbnail written", os.path.getsize(OUT), "bytes")

# Shared house style, matched to static/images/post/end-of-intelligence/*.svg
INK="#1f2937"; MUTED="#5b6472"; CARD="#fbfaf7"; CARDLINE="#e4e0d6"
INDIGO="#3949ab"; INDIGO_F="#dfe3f6"
TEAL="#0f766e"; TEAL_F="#d3ece8"
AMBER="#b45309"; AMBER_F="#fbe6c8"
ROSE="#be123c"; ROSE_F="#f6d6dd"
GREEN="#3f7d20"; GREEN_F="#dcecd0"
LIGHT="#f5e6b8"; WHITE="#ffffff"; GRID="#cfcabb"

STYLE = """<style>
  text { font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif; fill: #1f2937; }
  .t { font-size: 30px; font-weight: 700; }
  .s { font-size: 22px; fill: #5b6472; }
  .l { font-size: 24px; }
  .lb { font-size: 24px; font-weight: 700; }
  .sm { font-size: 22px; fill: #5b6472; }
  .n { font-size: 22px; fill: #5b6472; font-style: italic; }
  .big { font-size: 28px; font-weight: 700; }
  .mono { font-family: 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace; }
</style>"""

MARKERS = """<defs>
<marker id="ah-ink" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#1f2937"/></marker>
<marker id="ah-muted" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#5b6472"/></marker>
<marker id="ah-teal" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#0f766e"/></marker>
<marker id="ah-amber" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#b45309"/></marker>
<marker id="ah-indigo" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#3949ab"/></marker>
<marker id="ah-rose" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#be123c"/></marker>
<marker id="ah-green" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#3f7d20"/></marker>
</defs>"""

def esc(s):
    return s.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")

def svg(w, h, tid, title, desc, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-labelledby="{tid}-t {tid}-d">\n'
            f'<title id="{tid}-t">{esc(title)}</title>\n<desc id="{tid}-d">{esc(desc)}</desc>\n'
            f'{STYLE}\n{MARKERS}\n'
            f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="18" fill="{CARD}" stroke="{CARDLINE}" stroke-width="2"/>\n'
            f'{body}\n</svg>\n')

def box(x,y,w,h,fill=WHITE,stroke=INK,sw=2,rx=12,dash=None):
    d=f' stroke-dasharray="{dash}"' if dash else ''
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>'

def tx(x,y,s,cls="l",anchor="start",fill=None,weight=None,size=None,style=None,rot=None):
    st=[]
    if fill: st.append(f"fill:{fill}")
    if weight: st.append(f"font-weight:{weight}")
    if size: st.append(f"font-size:{size}px")
    if style: st.append(style)
    stattr=f' style="{";".join(st)}"' if st else ''
    tr=f' transform="rotate({rot})"' if rot else ''
    return f'<text x="{x}" y="{y}" class="{cls}" text-anchor="{anchor}"{stattr}{tr}>{esc(s)}</text>'

def line(x1,y1,x2,y2,stroke=INK,sw=3,marker="ink",dash=None):
    m=f' marker-end="url(#ah-{marker})"' if marker else ''
    d=f' stroke-dasharray="{dash}"' if dash else ''
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{sw}"{m}{d}/>'

def path(d,stroke=INK,sw=3,marker="ink",fill="none",dash=None):
    m=f' marker-end="url(#ah-{marker})"' if marker else ''
    da=f' stroke-dasharray="{dash}"' if dash else ''
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{m}{da}/>'

"""Drawings for the mistakes-section mockups, in the site's engraved line style.
Own code (the repo's vignettes.py is not reachable here). Classes match the site CSS."""
import json, math, re, chess
PIECE_KEYS={'r':'M11 9H16V12.6H19.6V9H24.','p':'M22 8.4A5.6 5.6 0 0 1 25','n':'M14.4 38C14.4 30.4 17.4 ',
            'k':'M20.6 4H23.4V6.8H26.2V9.','b':'M22 4.6A2.6 2.6 0 0 1 23','q':'M6.6 11.4A2.1 2.1 0 1 1 '}
_P=json.load(open('pieces.json')); PIECES={k:_P[v] for k,v in PIECE_KEYS.items()}
F=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.')

class Plate:
    def __init__(s,w,h,vb=None): s.w,s.h=w,h; s.vb=vb or f'0 0 {w} {h}'; s.paper=[]; s.hatch=[]; s.line=[]; s.faint=[]; s.mid=[]; s.top=[]; s.text=[]; s.flip=False
    def mirror(s):
        """Turn the drawing to face the other way; the captions move but stay readable."""
        s.flip=True
        swap={'start':'end','end':'start','middle':'middle'}
        s.text=[re.sub(r'text-anchor="(\w+)"',lambda m:f'text-anchor="{swap[m[1]]}"',
                       re.sub(r' x="([\d.]+)"',lambda m:f' x="{F(s.w-float(m[1]))}"',t)) for t in s.text]
    def svg(s,cls='vig__svg'):
        ink=(f'<g class="plate__ink"><path class="eng eng--1" d="{"".join(s.faint)}"/><path class="plate__paper" stroke="none" d="{"".join(s.paper)}"/>'
             f'<path class="eng eng--2" d="{"".join(s.hatch)}"/><path class="eng eng--3" d="{"".join(s.line)}"/>{"".join(s.mid)}</g>')
        art=f'{ink}<g class="plate__figure">{"".join(s.top)}</g>'
        if s.flip: art=f'<g transform="translate({F(s.w)} 0) scale(-1 1)">{art}</g>'
        return (f'<svg class="{cls}" viewBox="{s.vb}" preserveAspectRatio="xMidYMid meet" fill="none" stroke="currentColor" '
                f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{art}{"".join(s.text)}</svg>')
def rect_d(x0,y0,x1,y1): return f'M{F(x0)} {F(y0)}H{F(x1)}V{F(y1)}H{F(x0)}Z'
def poly_d(pts,close=True): return 'M'+'L'.join(f'{F(x)} {F(y)}' for x,y in pts)+('Z' if close else '')
def line_d(*pts): return poly_d(pts,False)
def hatch_rect(x0,y0,x1,y1,step):
    """45-degree engraving lines (rising to the right) clipped to a rectangle."""
    out=[]; c=x0+y0+step*.5
    while c<x1+y1:
        xa=max(x0,c-y1); xb=min(x1,c-y0)
        if xb-xa>1.2: out.append(f'M{F(xa)} {F(c-xa)}L{F(xb)} {F(c-xb)}')
        c+=step
    return ''.join(out)
def hatch_poly_v(x0,y0,x1,y1,step):   # vertical-ish wall texture
    out=[]; x=x0+step/2
    while x<x1: out.append(f'M{F(x)} {F(y0)}L{F(x)} {F(y1)}'); x+=step
    return ''.join(out)
def label(p,x,y,en,ru,tone='',anchor='middle',size=None,lh=22):
    cls='vig__hand'+(f' vig__hand--{tone}' if tone else ''); st=f' style="font-size:{size}px"' if size else ''
    for lang,t in (('en',en),('ru',ru)):
        parts=t.split('|'); ts=''.join(f'<tspan x="{F(x)}" dy="{0 if i==0 else lh}">{w}</tspan>' for i,w in enumerate(parts))
        p.text.append(f'<text class="{cls}"{st} data-l="{lang}" x="{F(x)}" y="{F(y)}" text-anchor="{anchor}">{ts}</text>')
def way(pts,tone='',w=3,head=11,dash=None,trim0=0,trim1=0,dot=True):
    """an arrow: halo, stroke, head; tone '' = ink"""
    pts=[list(q) for q in pts]
    def trim(a,b,t):
        d=math.dist(a,b); return [a[0]+(b[0]-a[0])*t/d, a[1]+(b[1]-a[1])*t/d] if d else a
    if trim0: pts[0]=trim(pts[0],pts[1],trim0)
    if trim1: pts[-1]=trim(pts[-1],pts[-2],trim1)
    (ax,ay),(bx,by)=pts[-2],pts[-1]; ang=math.atan2(by-ay,bx-ax)
    h1=(bx-head*math.cos(ang-.45),by-head*math.sin(ang-.45)); h2=(bx-head*math.cos(ang+.45),by-head*math.sin(ang+.45))
    d=poly_d(pts,False); hd=f'M{F(h1[0])} {F(h1[1])}L{F(bx)} {F(by)}L{F(h2[0])} {F(h2[1])}'
    sty=f'stroke-width:{w}'+('' if tone else ';stroke:currentColor')
    da=f' stroke-dasharray="{dash}"' if dash else ''
    cl=f'vig__way vig__way--{tone}' if tone else 'vig__way'
    out=f'<path class="vig__way-halo" d="{d}{hd}"/><path class="{cl}" style="{sty}"{da} d="{d}"/><path class="{cl}" style="{sty}" d="{hd}"/>'
    if dot:
        dc=f'vig__way-dot vig__way-dot--{tone}' if tone else 'vig__way-dot'
        out+=f'<circle class="{dc}" style="fill:{"var(--ink-"+("specimen" if tone=="specimen" else "target")+")" if tone else "currentColor"}" cx="{F(pts[0][0])}" cy="{F(pts[0][1])}" r="{w*1.3:.1f}"/>'
    return out
def ring(cx,cy,r,tone,w=2.4):
    return f'<circle class="vig__way-halo" style="stroke-width:{w+4}" cx="{F(cx)}" cy="{F(cy)}" r="{F(r)}"/><circle class="vig__way vig__way--{tone}" style="stroke-width:{w}" cx="{F(cx)}" cy="{F(cy)}" r="{F(r)}"/>'

# ---------- chess ----------
def piece(k,x,y,s):
    col='w' if k.isupper() else 'b'
    return f'<g class="piece piece--flat piece--{col}" transform="translate({F(x+s*.04)} {F(y+s*.03)}) scale({s*.92/44:.4f})">{PIECES[k.lower()]}</g>'
def board(p,x0,y0,s,fen,files=(0,7),ranks=(0,7),coords=True):
    b=chess.Board(fen if len(fen.split())>2 else fen+' - - 0 1')
    f0,f1=files; r0,r1=ranks; n,m=f1-f0+1,r1-r0+1
    X=lambda f:x0+(f-f0)*s; Y=lambda r:y0+(r1-r)*s
    p.paper.append(rect_d(x0,y0,x0+n*s,y0+m*s))
    for f in range(f0,f1+1):
        for r in range(r0,r1+1):
            if (f+r)%2==0: p.hatch.append(hatch_rect(X(f),Y(r),X(f)+s,Y(r)+s,s/8.5))
    p.line.append(rect_d(x0,y0,x0+n*s,y0+m*s)+rect_d(x0-3.5,y0-3.5,x0+n*s+3.5,y0+m*s+3.5))
    for sq,pc in b.piece_map().items():
        f,r=chess.square_file(sq),chess.square_rank(sq)
        if f0<=f<=f1 and r0<=r<=r1: p.mid.append(piece(pc.symbol(),X(f),Y(r),s))
    if coords:
        for f in range(f0,f1+1): p.text.append(f'<text class="vig__coord" style="font-size:11px" x="{F(X(f)+s/2)}" y="{F(y0+m*s+17)}" text-anchor="middle">{"abcdefgh"[f]}</text>')
        for r in range(r0,r1+1): p.text.append(f'<text class="vig__coord" style="font-size:11px" x="{F(x0-11)}" y="{F(Y(r)+s/2+4)}" text-anchor="middle">{r+1}</text>')
    return lambda q:(X(ord(q[0])-97)+s/2, Y(int(q[1])-1)+s/2)

FORK="2qr2k1/Q4ppp/8/3N4/2P5/1P6/5PPP/6K1 w"
MB="5rk1/5ppp/5n2/7Q/4B3/8/5PPP/6K1 w"; MA="5rk1/3n1ppp/8/7Q/4B3/8/5PPP/6K1 w"
def after(fen,*sans):
    b=chess.Board(fen+' - - 0 1')
    for m in sans: b.push_san(m)
    return b.fen()

def quiz_board(state):
    """Option A, decision 1. 0 rest, 1 played the fork, 2 checked first. 300x300, with coordinates."""
    s=33; p=Plate(300,300); x0,y0=22,8
    fen={0:FORK,1:after(FORK,'Ne7+','Kh8','Nxc8','Rd1#'),2:after(FORK,'h3')}[state]
    at=board(p,x0,y0,s,fen)
    if state==0:
        for t in ('c8','g8'): p.top.append(f'<path class="vig__lead" style="stroke-width:1.4;stroke-opacity:.9" stroke-dasharray="2 5" d="{line_d(at("e7"),at(t))}"/>')
        p.top.append(way([at('d5'),at('e7')],'',3,trim0=6,trim1=9))
    if state==1:
        p.top.append(way([at('d8'),at('d1')],'specimen',3.2,trim0=8,trim1=10))
        p.top.append(ring(*at('g1'),s*.55,'specimen'))
    if state==2: p.top.append(way([at('h2'),at('h3')],'target',3.2,trim0=7,trim1=9)); p.top.append(ring(*at('h2'),s*.42,'target',1.8))
    return p.svg()
GAME2="3r3k/pp5p/6pN/q7/2Q5/8/PP3PPP/6K1 w"   # your game: pawn on g6
PATT2="3r3k/pp4pp/7N/q7/2Q5/8/PP3PPP/6K1 w"   # the remembered picture: pawn on g7, Qg8+ Rxg8 Nf7# works
def memory_board(state):
    """Option A, decision 2: Philidor's smothered mate that isn't. 0 rest, 1 played the sacrifice, 2 looked first."""
    s=33; p=Plate(300,300); x0,y0=22,8
    fen={0:GAME2,1:after(GAME2,'Qg8+','Rxg8','Nf7+','Kg7'),2:after(GAME2,'Nf7+')}[state]
    at=board(p,x0,y0,s,fen)
    if state==0:
        p.top.append(way([at('h6'),at('f7')],'',2.2,head=8,dash='4 5',trim0=9,trim1=10,dot=False))
        p.top.append(way([at('c4'),at('g8')],'',3,trim0=8,trim1=10))
    if state==1:
        p.top.append(ring(*at('g6'),s*.52,'specimen'))
        p.top.append(way([at('h8'),at('g7')],'specimen',3,head=9,trim0=8,trim1=8))
    if state==2:
        p.top.append(ring(*at('g6'),s*.52,'target',1.8))
        for t in ('d8','h8'): p.top.append(f'<path class="vig__way vig__way--target" style="stroke-width:1.8" stroke-dasharray="2 5" d="{line_d(at("f7"),at(t))}"/>')
    return p.svg()
def tilt_graph(state,w=300,h=300):
    """Option A, decision 3: a sketch, not a game. 0 the drop only, 1 amber drift, 2 green pressure."""
    p=Plate(w,h); base=96; left=20; right=w-14; drop=(96,150)
    p.line.append(line_d((left,20),(left,h-40)))
    p.faint.append(line_d((left,base),(right,base)))
    label(p,right-2,base+24,'even','равно',anchor='end',size=19)
    p.top.append(f'<path class="vig__handink vig__handink--m" d="M{left} {base-3}Q{left+34} {base-9} {left+56} {base}L{drop[0]} {drop[1]}"/>')
    p.top.append(f'<circle class="vig__way-dot" style="fill:currentColor" cx="{drop[0]}" cy="{drop[1]}" r="5"/>')
    label(p,drop[0]-12,drop[1]+30,'a pawn|gone','минус|пешка',size=20,lh=21)
    am='M96 150Q140 152 172 170T236 214T286 246'; gr='M96 150L120 130L136 142L162 112L178 128L208 96L226 110L258 78L286 70'
    if state in (0,):
        p.top.append(f'<path class="vig__lead" stroke-dasharray="3 6" d="M100 150H{right}"/>')
        label(p,200,186,'what now?','и что теперь?',size=21)
    if state==1:
        p.top.append(way([(96,150),(140,152),(172,170),(206,192),(236,214),(262,232),(286,246)],'specimen',3,head=10,dot=False))
        label(p,196,272,'you just defend','только защищаетесь','specimen',size=21)
    if state==2:
        pts=[(96,150),(120,130),(136,142),(162,112),(178,128),(208,96),(226,110),(258,78),(286,70)]
        p.top.append(way(pts,'target',3,head=10,dot=False))
        label(p,196,48,'you set problems','ставите задачи','target',size=21)
    return p.svg()

# small multiples for option B: crop boards with notation under (drawn in HTML, not in svg)
def mini_fork():
    s=26; p=Plate(240,232); at=board(p,22,6,s,after(FORK,'Ne7+','Kh8','Nxc8'))
    p.top.append(way([at('e7'),at('c8')],'',2.4,head=9,trim0=6,trim1=8))
    p.top.append(way([at('d8'),at('d1')],'specimen',2.8,head=10,trim0=7,trim1=9))
    p.top.append(ring(*at('g1'),s*.55,'specimen',2))
    return p.svg()
def mini_memory():
    """two crops, same size: the remembered picture and your game; the only difference is the g-pawn"""
    s=20; p=Plate(300,150)
    a=board(p,16,8,s,PATT2,(2,7),(3,7)); p.top.append(way([a('c4'),a('g8')],'',2.2,head=8,trim0=6,trim1=7))
    b=board(p,166,8,s,GAME2,(2,7),(3,7)); p.top.append(way([b('c4'),b('g8')],'specimen',2.2,head=8,trim0=6,trim1=7))
    p.top.append(ring(*b('g6'),s*.55,'specimen',2))
    label(p,76,146,'memory: mate','в памяти: мат',size=18)
    label(p,226,146,'board: no mate','на доске: мата нет','specimen',size=18)
    return p.svg()
def mini_tilt():
    p=Plate(300,200); base=60; left=14; right=290
    p.line.append(line_d((left,12),(left,186))); p.faint.append(line_d((left,base),(right,base)))
    p.top.append(f'<path class="vig__handink vig__handink--m" d="M{left} {base-2}Q44 {base-6} 62 {base}L80 104"/>')
    p.top.append('<circle class="vig__way-dot" style="fill:currentColor" cx="80" cy="104" r="4.5"/>')
    p.top.append(way([(80,104),(120,106),(150,120),(180,138),(212,154),(244,168),(282,178)],'specimen',2.8,head=9,dot=False))
    p.top.append(way([(80,104),(100,88),(114,98),(136,72),(150,84),(176,58),(192,68),(220,44),(282,36)],'target',2.8,head=9,dot=False))
    label(p,58,136,'a pawn|gone','минус|пешка',size=17,lh=18)
    label(p,286,base+22,'even','равно',anchor='end',size=16)
    label(p,186,196,'you just defend','только защищаетесь','specimen',size=17)
    label(p,196,24,'you set problems','ставите задачи','target',size=17)
    return p.svg()

# ---------- climbing ----------
# One person, side on, facing the wall on the right. Segment lengths are a real
# body's share of its height (shoulder to hip .29, thigh and shin .245 each,
# upper arm .186, forearm .146, head .13), so a pose that can't be held can't be
# drawn either: ik() places the elbow and the knee, and they only bend the way
# they do on a person (the knee towards the wall, the elbow down).
H=165; UA,FA,TH,SH,TORSO=(round(H*k,1) for k in (.186,.146,.245,.245,.288))
def ik(a,c,l1,l2,side):
    d=max(1e-6,math.dist(a,c)); d2=min(d,l1+l2-.01); k=(l1*l1-l2*l2+d2*d2)/(2*d2); h=math.sqrt(max(0,l1*l1-k*k))
    ux,uy=(c[0]-a[0])/d,(c[1]-a[1])/d
    return (a[0]+ux*k-uy*h*side,a[1]+uy*k+ux*h*side)
def curve(pts):
    """closed Catmull-Rom through the points, in relative steps on a .1 grid (short, and no drift)"""
    pts=[(round(x,1),round(y,1)) for x,y in pts]; n=len(pts); d=f'M{F(pts[0][0])} {F(pts[0][1])}c'; out=[]
    for i in range(n):
        p0,p1,p2,p3=(pts[(i+j)%n] for j in (-1,0,1,2))
        out+=[(p2[0]-p0[0])/6,(p2[1]-p0[1])/6,p2[0]-(p3[0]-p1[0])/6-p1[0],p2[1]-(p3[1]-p1[1])/6-p1[1],p2[0]-p1[0],p2[1]-p1[1]]
    nums=[re.sub(r'^(-?)0\.',r'\1.',F(v)).replace('-0','0') if F(v)!='-0' else '0' for v in out]
    return d+''.join(v if i==0 or v[0]=='-' else ' '+v for i,v in enumerate(nums))+'Z'
def along(a,b,prof):
    """an outline round a bone: prof is (share of the bone, width in front, width behind)"""
    L=math.dist(a,b); ux,uy=(b[0]-a[0])/L,(b[1]-a[1])/L; nx,ny=uy,-ux
    at=lambda t,w:(a[0]+ux*L*t+nx*w,a[1]+uy*L*t+ny*w)
    return curve([at(t,f) for t,f,_ in prof]+[at(t,-k) for t,_,k in reversed(prof)])
THIGH=[(-.2,3.4,5),(-.04,7,9.4),(.16,8,9.6),(.42,7.8,7.8),(.75,6.1,5.4),(.97,5.2,4.6),(1.08,3,2.6)]
SHIN=[(-.1,3.2,2.4),(.04,4.9,4.2),(.28,4.1,6.6),(.55,3.4,5.2),(.85,2.9,3),(1.05,2.6,2.6)]
UPPER=[(-.16,2.6,3),(.02,5,5.2),(.4,4.7,4.2),(.8,3.7,3.6),(1.06,2.4,2.6)]
FORE=[(-.1,2.2,2.2),(.08,3.7,3.7),(.32,4.1,4.3),(.7,2.9,3),(1.04,2.1,2.2)]
TRUNK=[(-.2,3.2,4.6),(-.02,7.4,8),(.25,9.6,9),(.55,8,7.6),(.78,7.6,8.4),(.96,7.8,11.2),(1.1,6.4,10.4),(1.2,3,5)]
def torso(sh,hip): return along(sh,hip,TRUNK)
def shade(a,b,prof,t0,t1,step=3.3,deep=.62):
    """the engraver's strokes on the shaded side, behind the bone: from the contour inwards, longest in the middle"""
    L=math.dist(a,b); ux,uy=(b[0]-a[0])/L,(b[1]-a[1])/L; nx,ny=uy,-ux; out=''
    def back(t):
        for (p,_,k),(q,_,m) in zip(prof,prof[1:]):
            if p<=t<=q: return k+(m-k)*(t-p)/(q-p)
        return 0
    n=max(2,round((t1-t0)*L/step))
    for i in range(n+1):
        t=t0+(t1-t0)*i/n; k=back(t); w=k*deep*(.3+.7*math.sin(math.pi*(i+.5)/(n+1)))*(1,.72,.9,.6)[i%4]
        q=lambda t,w:(a[0]+ux*L*t-nx*w,a[1]+uy*L*t-ny*w)
        out+=line_d(q(t,k-.2),q(t+w*1.25/L,k-w))
    return out
def head_d(c,tilt):
    prof=[(-.5,.62),(-.8,.1),(-.76,-.5),(-.32,-.94),(.24,-.96),(.62,-.6),(.7,-.2),(.91,.16),(.73,.28),(.72,.5),(.6,.76),(.34,.86),(.08,.86)]
    r=H*.13/2; k,z=math.cos(tilt),math.sin(tilt)
    return curve([(c[0]+r*(x*k-y*z),c[1]+r*(x*z+y*k)) for x,y in prof])
def hand_d(w,g,grip):
    """gripping: the palm comes up from the wrist and the fingers fold over the edge; open: a flat hand"""
    if not grip: return along(w,g,[(-.1,2,2),(.3,2.9,2.9),(.7,2.6,2.4),(1,1.3,1.3)])
    x,y=g; return curve([(w[0]-2.2,w[1]),(x-9,y-3.5),(x-6.5,y-6.4),(x-1,y-5.2),(x+1.2,y-2.6),(x-3,y-1.6),(x-4.4,y+1.5),(w[0]+2.4,w[1]+.6)])
def foot_d(an,toe):
    """a climbing shoe: ankle, heel, a thin sole, the toe"""
    L=math.dist(an,toe); ux,uy=(toe[0]-an[0])/L,(toe[1]-an[1])/L; at=lambda t,w:(an[0]+ux*t-uy*w,an[1]+uy*t+ux*w)
    return curve([at(-3.4,-2.6),at(3.4,-3.4),at(L*.55,-2.7),at(L-.5,-1.8),at(L+1,.6),at(L-2,2),at(L*.45,2.5),at(-1,6.4),at(-5.4,5),at(-5,1)])
def man(sh,hip,hands,feet,grip=(True,True),tilt=-.25,mus=(),neck=(3,-19)):
    """hands: where the fingers hold (first the near one). feet: (ankle, toe). mus: (segment, limb, tone)."""
    assert abs(math.dist(sh,hip)-TORSO)<2,('torso',math.dist(sh,hip),TORSO)
    A=[];G=[]
    for n,h in enumerate(hands):
        w=(h[0]-7.5,h[1]+8.5) if grip[n] else (h[0]+(sh[0]-h[0])*.12,h[1]+10)
        assert math.dist(sh,w)<=UA+FA+.5,('arm',n,math.dist(sh,w),UA+FA)
        A.append((sh,ik(sh,w,UA,FA,1 if w[0]>sh[0] else -1),w,h))
    for n,(an,toe) in enumerate(feet):
        assert math.dist(hip,an)<=TH+SH+.5,('leg',n,math.dist(hip,an),TH+SH)
        G.append((hip,ik(hip,an,TH,SH,-1),an,toe))
    hd=(sh[0]+neck[0],sh[1]+neck[1])
    arm=lambda n:along(A[n][0],A[n][1],UPPER)+along(A[n][1],A[n][2],FORE)+hand_d(A[n][2],A[n][3],grip[n])
    leg=lambda n:along(G[n][0],G[n][1],THIGH)+along(G[n][1],G[n][2],SHIN)+foot_d(G[n][2],G[n][3])
    trunk=torso(sh,hip)+along((sh[0]-1,sh[1]-1),(hd[0]-2,hd[1]+5),[(-.1,6.4,5.4),(.3,4.8,5),(.7,4.7,5.2),(1,4.4,5.6)])+head_d(hd,tilt)
    # drawn like the plates: a contour (the stroke lies under the paper fill, so
    # the parts of one limb share one line), a few strokes of shade, and the
    # muscle the row is about as the only solid shape
    part=lambda d,w=3:f'<path fill="var(--bg)" stroke-width="{w}" style="paint-order:stroke" d="{d}"/>'
    fine=lambda d,w=.8:f'<path stroke-width="{w}" d="{d}"/>'
    armshade=lambda n:shade(A[n][0],A[n][1],UPPER,.35,.75,deep=.75)+shade(A[n][1],A[n][2],FORE,.12,.5,deep=.75)
    legshade=lambda n:shade(G[n][0],G[n][1],THIGH,.16,.72,deep=.95)+shade(G[n][1],G[n][2],SHIN,.1,.55,deep=1.05)
    r=H*.13/2; k,z=math.cos(tilt),math.sin(tilt); on=lambda x,y:(hd[0]+r*(x*k-y*z),hd[1]+r*(x*z+y*k))
    hair=''.join(line_d(on(*u),on(*v)) for u,v in (((-.3,-.86),(-.02,-.5)),((-.55,-.66),(-.22,-.28)),((-.7,-.36),(-.38,-.02)),((-.72,-.02),(-.46,.26))))   # cropped hair
    M=''
    for kind,i,tone in mus:   # on the limb, where the muscle is
        a,b,prof={'thigh':(G[i][0],G[i][1],[(.06,6,-1),(.3,7.4,1.4),(.6,6.4,1.4),(.9,4.4,-1)]),
                  'upper':(A[i][0],A[i][1],[(.2,3.8,-.4),(.44,5,1.4),(.7,4,1.2),(.96,2,0)]),
                  'fore':(A[i][1],A[i][2],[(0,2.4,1.6),(.28,3.4,2.6),(.62,2.4,1.8),(1,1,.6)])}[kind]
        M+=f'<path style="fill:var(--ink-{tone});stroke:none" d="{along(a,b,prof)}"/>'
    far=''.join(part(f(n),2.4) for f,q in ((leg,G),(arm,A)) for n in range(1,len(q)))
    trunkshade=shade(sh,hip,TRUNK,.2,.98,deep=.85)
    # the shoulder stays open: paper over the arm's rounded end, inside the chest
    cap=f'<circle fill="var(--bg)" stroke="none" cx="{F(sh[0])}" cy="{F(sh[1])}" r="7.7"/>'
    return (f'<g class="climber" fill="none" stroke="currentColor"><g stroke-opacity=".62">{far}</g>{part(trunk+leg(0))}{fine(trunkshade+legshade(0)+hair)}'
            f'{part(arm(0))}{cap}{fine(armshade(0))}{M}</g>')
def hold(p,X,y):
    p.paper.append(poly_d([(X,y-4),(X-10,y-2),(X-10,y+3),(X,y+6)])); p.line.append(poly_d([(X,y-4),(X-10,y-2),(X-10,y+3),(X,y+6)]))
def wall_strip(p,X,y0,y1,w=16):
    p.paper.append(rect_d(X,y0,X+w,y1)); p.hatch.append(hatch_rect(X,y0,X+w,y1,6)); p.line.append(line_d((X,y0),(X,y1))+line_d((X+w,y0),(X+w,y1)))
def foot(X,y,back=17,lift=6): return ((X-6-back,y-4.8-lift),(X-6,y-4.8))   # the toe on the hold at y
STRAIGHT,BENT=(22,204),(30,186)   # the hand hold and the foot hold of each pose
def straight(X,**k):   # hips in, arms long, standing on the legs
    t,f=STRAIGHT; return man((X-44,72),(X-24,115),[(X-6,t-2),(X-6,t-2)],[foot(X,f),foot(X,f,13,9)],neck=(-4.5,-19),tilt=-.35,**k)
def bent(X,**k):       # hanging off bent arms, hips out
    t,f=BENT; return man((X-45,64),(X-62,108.5),[(X-6,t-2),(X-6,t-2)],[foot(X,f),foot(X,f,14,8)],**k)
def gauge(p,x,top_fill,tone,need=150,y0=40,y1=200,w=16):
    p.paper.append(rect_d(x,y0,x+w,y1)); p.line.append(rect_d(x,y0,x+w,y1))
    p.mid.append(f'<path d="{rect_d(x+3,top_fill,x+w-3,y1-3)}" stroke="none" style="fill:var(--ink-{tone})"/>')
    p.top.append(f'<path class="vig__lead" style="stroke:var(--fg);stroke-width:1.4;stroke-opacity:1" stroke-dasharray="4 3" d="M{x-6} {need}H{x+w+6}"/>')

def gap(x0,x1,y):
    return (f'<path class="vig__way-halo" style="stroke-width:6" d="M{x0} {y}H{x1}"/><path class="vig__way vig__way--specimen" style="stroke-width:2.2" d="M{x0} {y}H{x1}M{x0} {y-7}V{y+7}M{x1} {y-7}V{y+7}"/>')
def strain(X,y=20):
    out=''
    for a in (165,200,235):
        r=math.radians(a); out+=f'<path class="vig__weakline" d="{line_d((X-10+13*math.cos(r),y+13*math.sin(r)),(X-10+21*math.cos(r),y+21*math.sin(r)))}"/>'
    return out
def anat(p,x,y,t,anchor='end'):
    p.text.append(f'<text class="vig__anat" x="{F(x)}" y="{F(y)}" text-anchor="{anchor}">{t}</text>')
MIDWAY=(16,48,84,126,166,206)
def beta_wall(X):   # on the wall, one hand off, two dashed guesses; the holding forearm works while you think
    fig=man((X-46,76),(X-44,123.5),[(X-6,82),(X-84,72)],[foot(X,206),foot(X,206,13,9)],grip=(True,False),tilt=-.35,mus=[('fore',0,'specimen')])
    g=way([(X-82,60),(X-66,32),(X-14,46)],'specimen',2,head=8,dash='4 4',dot=False)+way([(X-87,58),(X-74,12),(X-14,14)],'specimen',2,head=8,dash='4 4',dot=False)
    return fig+g
def beta_ground(X,g):
    sight=f'<path class="vig__way vig__way--target" style="stroke-width:1.6" stroke-dasharray="2 5" d="M{X-86} {g-157}L{X-30} {g-112}"/>'
    return sight+man((X-103,g-135),(X-104,g-87.5),[(X-70,g-176),(X-66,g-130)],[((X-108,g-8),(X-90,g-3)),((X-96,g-8),(X-78,g-3))],grip=(False,False))
# rung figures for climbing option A: 220 wide x 220 tall, wall edge at X=214 (holds stick out left of it)
RW,RH,RX=220,220,214
def rung(k,fix,mirror=False):   # mirror: the fix on the wall's far side (wide screens)
    p=Plate(RW,RH)
    if k==0:   # overgripping: same pose, force gauge differs
        for y in STRAIGHT: hold(p,RX,y)
        p.top.append(straight(RX,mus=[('fore',0,'target' if fix else 'specimen')]))
        p.top.append(f'<path class="vig__lead" style="stroke-opacity:1" d="M154 39H187"/>'); anat(p,150,44.5,'FDP')
        if fix: gauge(p,40,152,'target'); label(p,30,17,'just enough','сколько нужно','target',size=24,anchor='start')
        else:   gauge(p,40,44,'specimen'); p.top.append(strain(RX)); label(p,30,17,'all you’ve got','изо всех сил','specimen',size=24,anchor='start')
    if k==1:
        for y in (STRAIGHT if fix else BENT): hold(p,RX,y)
        if fix:
            p.top.append(straight(RX,mus=[('thigh',0,'target')]))
            p.top.append(way([(160,208),(160,172)],'target',2.6,head=9,dot=False))
            label(p,4,124,'quads push,|hips in','толкают бёдра,|таз у стены','target',size=24,lh=24,anchor='start')
        else:
            p.top.append(bent(RX,mus=[('upper',0,'specimen')]))
            p.top.append(gap(RX-43,RX-4,97))
            label(p,6,164,'biceps pull,|hips out','тянет бицепс,|таз висит','specimen',size=24,lh=24,anchor='start')
    if k==2:
        for y in ((22,62,102,142,182) if fix else MIDWAY): hold(p,RX,y)
        if fix:
            g=212; p.line.append(line_d((0,g),(RW,g)))
            p.top.append(beta_ground(RX,g))
            p.top.append(way([(RX-22,182),(RX-22,24)],'target',2.4,head=9,dot=False)+''.join(f'<circle class="vig__way-dot" style="fill:var(--ink-target)" cx="{RX-22}" cy="{y}" r="3.6"/>' for y in (182,142,102,62)))
            label(p,1 if mirror else 6,164,'read it|from here','читаете|с земли','target',size=24,lh=24,anchor='start')
        else:
            p.top.append(beta_wall(RX))
            label(p,6,164,'where|now?','и куда|теперь?','specimen',size=24,lh=24,anchor='start')
    if mirror: p.mirror()
    return p.svg()

# pairs for climbing option B: 400x240, wall at 168 and 368 (wrong left, fix right)
def pair(k):
    p=Plate(400,250)
    for X in (178,378):
        p.paper.append(rect_d(X,6,X+16,226)); p.hatch.append(hatch_rect(X,6,X+16,226,6)); p.line.append(line_d((X,6),(X,226))+line_d((X+16,6),(X+16,226)))
    if k==0:
        for X,t in ((178,'specimen'),(378,'target')):
            for y in STRAIGHT: hold(p,X,y)
            p.top.append(straight(X,mus=[('fore',0,t)]))
        gauge(p,40,44,'specimen',150,40,200,14); gauge(p,240,152,'target',150,40,200,14); p.top.append(strain(178))
        label(p,100,246,'all you’ve got','изо всех сил','specimen',size=19)
        label(p,300,246,'just enough','сколько нужно','target',size=19)
    if k==1:
        for X,q in ((178,BENT),(378,STRAIGHT)):
            for y in q: hold(p,X,y)
        p.top.append(bent(178,mus=[('upper',0,'specimen')])); p.top.append(straight(378,mus=[('thigh',0,'target')]))
        p.top.append(gap(135,174,97))
        p.top.append(way([(314,214),(314,186)],'target',2.4,head=9,dot=False))
        label(p,100,246,'biceps pull','тянет бицепс','specimen',size=19)
        label(p,300,246,'quads push','толкают бёдра','target',size=19)
    if k==2:
        for X,q in ((178,MIDWAY),(378,(22,62,102,142,182))):
            for y in q: hold(p,X,y)
        p.top.append(beta_wall(178))
        g=214; p.line.append(line_d((214,g),(378,g)))
        p.top.append(beta_ground(378,g))
        p.top.append(way([(356,182),(356,24)],'target',2.4,head=9,dot=False)+''.join(f'<circle class="vig__way-dot" style="fill:var(--ink-target)" cx="356" cy="{y}" r="3.6"/>' for y in (182,142,102,62)))
        label(p,100,246,'where now?','и куда теперь?','specimen',size=19)
        label(p,300,246,'read from the ground','читаете с земли','target',size=19)
    return p.svg()

if __name__=='__main__':
    D={}
    for st in (0,1,2): D[f'quiz{st}']=quiz_board(st); D[f'mem{st}']=memory_board(st); D[f'tilt{st}']=tilt_graph(st)
    D['mini_fork']=mini_fork(); D['mini_mem']=mini_memory(); D['mini_tilt']=mini_tilt()
    for k in range(3):
        D[f'rung{k}w']=rung(k,False); D[f'rung{k}r']=rung(k,True); D[f'pair{k}']=pair(k)
    json.dump(D,open('drawings.json','w')); print({k:len(v) for k,v in D.items()})

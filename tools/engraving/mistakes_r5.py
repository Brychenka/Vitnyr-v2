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
UA=FA=30; TH=SH=44; TORSO=56
def ik(a,c,l1,l2,side):
    d=max(1e-6,math.dist(a,c)); d2=min(d,l1+l2-.01); k=(l1*l1-l2*l2+d2*d2)/(2*d2); h=math.sqrt(max(0,l1*l1-k*k))
    ux,uy=(c[0]-a[0])/d,(c[1]-a[1])/d
    return (a[0]+ux*k-uy*h*side,a[1]+uy*k+ux*h*side)
def man(sh,hip,hands,feet,es=1,ks=-1,head=None,r=10,mus=()):
    for h in hands: assert math.dist(sh,h)<=UA+FA+1,('arm',math.dist(sh,h))
    for f_ in feet: assert math.dist(hip,f_)<=TH+SH+1,('leg',math.dist(hip,f_))
    assert abs(math.dist(sh,hip)-TORSO)<3,('torso',math.dist(sh,hip))
    L=math.dist(sh,hip); hd=head or (sh[0]+(sh[0]-hip[0])/L*20-3,sh[1]+(sh[1]-hip[1])/L*20)
    P=lambda q:'M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in q)
    ess=es if isinstance(es,(list,tuple)) else [es]*9; kss=ks if isinstance(ks,(list,tuple)) else [ks]*9
    A=[(sh,ik(sh,h,UA,FA,ess[n]),h) for n,h in enumerate(hands)]; G=[(hip,ik(hip,f_,TH,SH,kss[n]),f_) for n,f_ in enumerate(feet)]
    t=P([sh,hip]); th=''.join(P(q[:2]) for q in A); tn=''.join(P(q[1:]) for q in A)+''.join(P(q[1:]) for q in G); lg=''.join(P(q[:2]) for q in G)
    c=f'cx="{hd[0]:.1f}" cy="{hd[1]:.1f}"'
    seg={'upper':lambda i:(A[i][0],A[i][1]),'fore':lambda i:(A[i][1],A[i][2]),'thigh':lambda i:(G[i][0],G[i][1]),'shin':lambda i:(G[i][1],G[i][2])}
    M=''
    for kind,i,tone in mus:
        a,b=seg[kind](i); mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2; L2=math.dist(a,b)/2; ang=math.degrees(math.atan2(b[1]-a[1],b[0]-a[0]))
        w=7.5 if kind in ('thigh','shin') else 6
        M+=(f'<ellipse class="vig__muscle" style="fill:var(--ink-{tone});fill-opacity:.32;stroke:var(--ink-{tone});stroke-width:1.4" cx="{mx:.1f}" cy="{my:.1f}" rx="{L2*.92:.1f}" ry="{w}" transform="rotate({ang:.1f} {mx:.1f} {my:.1f})"/>')
    return (f'<path class="plate__halo" d="{t}{th}{tn}{lg}"/><circle class="plate__halo" style="fill:var(--bg)" stroke="none" {c} r="{r+3}"/>{M}'
            f'<g class="person"><path class="person--torso" d="{t}"/><path class="person--thick" d="{th}"/><path class="person--leg" d="{lg}"/><path class="person--thin" d="{tn}"/><circle class="person__head" {c} r="{r}"/></g>')
def hold(p,X,y):
    p.paper.append(poly_d([(X,y-4),(X-10,y-2),(X-10,y+3),(X,y+6)])); p.line.append(poly_d([(X,y-4),(X-10,y-2),(X-10,y+3),(X,y+6)]))
def wall_strip(p,X,y0,y1,w=16):
    p.paper.append(rect_d(X,y0,X+w,y1)); p.hatch.append(hatch_rect(X,y0,X+w,y1,6)); p.line.append(line_d((X,y0),(X,y1))+line_d((X+w,y0),(X+w,y1)))
def bent(X,**k): return dict(**k,sh=(X-36,66),hip=(X-65,114),hands=[(X-8,30),(X-8,33)],feet=[(X-8,178),(X-8,179)],ks=1)
def straight(X,**k): return dict(**k,sh=(X-24,87),hip=(X-19,143),hands=[(X-8,30),(X-8,33)],feet=[(X-8,178),(X-8,181)],ks=1)
def gauge(p,x,top_fill,tone,need=150,y0=40,y1=200,w=16):
    p.paper.append(rect_d(x,y0,x+w,y1)); p.line.append(rect_d(x,y0,x+w,y1))
    p.mid.append(f'<path d="{rect_d(x+3,top_fill,x+w-3,y1-3)}" stroke="none" style="fill:var(--ink-{tone})"/>')
    p.top.append(f'<path class="vig__lead" style="stroke:var(--fg);stroke-width:1.4;stroke-opacity:1" stroke-dasharray="4 3" d="M{x-6} {need}H{x+w+6}"/>')

def gap(x0,x1,y):
    return (f'<path class="vig__way-halo" style="stroke-width:6" d="M{x0} {y}H{x1}"/><path class="vig__way vig__way--specimen" style="stroke-width:2.2" d="M{x0} {y}H{x1}M{x0} {y-7}V{y+7}M{x1} {y-7}V{y+7}"/>')
def strain(X,y=31):
    out=''
    for a in (150,185,220):
        r=math.radians(a); out+=f'<path class="vig__weakline" d="{line_d((X-8+12*math.cos(r),y+12*math.sin(r)),(X-8+20*math.cos(r),y+20*math.sin(r)))}"/>'
    return out
def anat(p,x,y,t,anchor='end'):
    p.text.append(f'<text class="vig__anat" x="{F(x)}" y="{F(y)}" text-anchor="{anchor}">{t}</text>')
def beta_wall(X):   # on the wall, one hand off, two dashed guesses; the holding forearm works while you think
    sh,hip=(X-38,95),(X-36,150)
    fig=man(sh,hip,[(X-8,102),(X-64,88)],[(X-8,180),(X-8,184)],es=[1,-1],ks=1,mus=[('fore',0,'specimen')])
    g=way([(X-74,94),(X-62,62),(X-14,60)],'specimen',2,head=8,dash='4 4',dot=False)+way([(X-80,92),(X-74,36),(X-14,22)],'specimen',2,head=8,dash='4 4',dot=False)
    return fig+g
def beta_ground(X,g):
    sight=f'<path class="vig__way vig__way--target" style="stroke-width:1.6" stroke-dasharray="2 5" d="M{X-92} {g-158}L{X-30} {g-112}"/>'
    return sight+man((X-102,g-142),(X-103,g-86),[(X-72,g-182),(X-78,g-122)],[(X-112,g-1),(X-94,g-1)],es=[1,-1],ks=-1)
# rung figures for climbing option A: 220 wide x 220 tall, wall edge at X=214 (holds stick out left of it)
RW,RH,RX=220,220,214
def rung(k,fix,mirror=False):   # mirror: the fix on the wall's far side (wide screens)
    p=Plate(RW,RH)
    if k==0:   # overgripping: same pose, force gauge differs
        for y in (32,180): hold(p,RX,y)
        p.top.append(man(**straight(RX,mus=[('fore',0,'target' if fix else 'specimen')])))
        p.top.append(f'<path class="vig__lead" style="stroke-opacity:1" d="M176 45H198"/>'); anat(p,172,50,'FDP')
        if fix: gauge(p,40,152,'target'); label(p,30,24 if mirror else 30,'just enough','сколько нужно','target',size=24,anchor='start')
        else:   gauge(p,40,44,'specimen'); p.top.append(strain(RX)); label(p,30,30,'all you’ve got','изо всех сил','specimen',size=24,anchor='start')
    if k==1:
        for y in (32,180): hold(p,RX,y)
        if fix:
            p.top.append(man(**straight(RX,mus=[('thigh',0,'target')])))
            p.top.append(way([(132,214),(132,184)],'target',2.6,head=9,dot=False))
            label(p,10,108,'quads push,|hips in','толкают бёдра,|таз у стены','target',size=24,lh=24,anchor='start')
        else:
            p.top.append(man(**bent(RX,mus=[('upper',0,'specimen')])))
            p.top.append(gap(RX-55,RX-4,112))
            label(p,6,164,'biceps pull,|hips out','тянет бицепс,|таз висит','specimen',size=24,lh=24,anchor='start')
    if k==2:
        for y in (22,62,102,142,182): hold(p,RX,y)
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
            for y in (32,180): hold(p,X,y)
            p.top.append(man(**straight(X,mus=[('fore',0,t)])))
        gauge(p,40,44,'specimen',150,40,200,14); gauge(p,240,152,'target',150,40,200,14); p.top.append(strain(178))
        label(p,100,246,'all you’ve got','изо всех сил','specimen',size=19)
        label(p,300,246,'just enough','сколько нужно','target',size=19)
    if k==1:
        for X in (178,378):
            for y in (32,180): hold(p,X,y)
        p.top.append(man(**bent(178,mus=[('upper',0,'specimen')]))); p.top.append(man(**straight(378,mus=[('thigh',0,'target')])))
        p.top.append(gap(123,174,112))
        p.top.append(way([(314,214),(314,186)],'target',2.4,head=9,dot=False))
        label(p,100,246,'biceps pull','тянет бицепс','specimen',size=19)
        label(p,300,246,'quads push','толкают бёдра','target',size=19)
    if k==2:
        for X in (178,378):
            for y in (22,62,102,142,182): hold(p,X,y)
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

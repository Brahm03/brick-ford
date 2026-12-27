"""Brick kit: buildings are lists of bricks. 1 unit = 1 stud, brick = 1.2 high, plate = 0.4."""
import random
H=1.2; P=0.4
COL={ # sRGB
'white':'f2f1ec','lgray':'a3a9ad','dgray':'63696e','black':'23262a','tan':'dcc598','dtan':'978762','brown':'5e3420','dbrown':'3a2115',
'red':'b3130f','dred':'74121a','orange':'d9741a','dorange':'9c4a17','yellow':'f2bd1d','cream':'f0e2b6','green':'287f46','dgreen':'1d4a34',
'lime':'92b81f','olive':'7d7a4e','sgreen':'7c9a86','blue':'1257a8','dblue':'1c3454','azure':'2e8fc0','sblue':'6b8197','sky':'8fbfdd',
'nougat':'c98a63','glass':'9cc7dc','water':'3f9fd0','lamp':'ffe2a0','steel':'b9bfc6','straw':'cba54a','pink':'d98fae','paint':'ffffff',
'turq':'1b9aa0','sand':'d3b183','mud':'b48a5e','lbrick':'b2603a','stone':'c8bea6','lblue':'a9cfe0'}
CI={k:i for i,k in enumerate(COL)}
BOX,TILE,SLOPE,CYL,CONE,BALL=range(6)
PLA,WIN,WAT,MET,PAINT,LAMP=range(6)

class Build:
    def __init__(s,name,size=1,seed=1): s.name=name; s.size=size; s.b=[]; s.r=random.Random(name); s.spin=None
    def add(s,shape,x,y,z,w,h,d,c,rot=0,mat=PLA): s.b.append([shape,x,y,z,w,h,d,CI[c],rot,mat]); return s
    # corner-based helpers: x0,z0 = min corner
    def box(s,x0,y,z0,w,h,d,c,mat=PLA): return s.add(BOX,x0+w/2,y,z0+d/2,w,h,d,c,0,mat)
    def tile(s,x0,y,z0,w,h,d,c,mat=PLA): return s.add(TILE,x0+w/2,y,z0+d/2,w,h,d,c,0,mat)
    def cyl(s,x,y,z,r,h,c,mat=PLA): return s.add(CYL,x,y,z,2*r,h,2*r,c,0,mat)
    def cone(s,x,y,z,r,h,c,mat=PLA): return s.add(CONE,x,y,z,2*r,h,2*r,c,0,mat)
    def ball(s,x,y,z,r,c,mat=PLA): return s.add(BALL,x,y-r,z,2*r,2*r,2*r,c,0,mat)
    def slab(s,x0,y,z0,w,d,c,h=P,studs=False,n=4):
        """Plate layer made of pieces up to n x n."""
        i=x0
        while i<x0+w-1e-6:
            a=min(n,x0+w-i); j=z0
            while j<z0+d-1e-6:
                e=min(n,z0+d-j); (s.box if studs else s.tile)(i,y,j,a,h,e,c); j+=e
            i+=a
    def run(s,x0,y,z0,L,axis,h,c,par,gaps=()):
        """One course of a wall, 1 stud thick, with running bond."""
        cuts=[(0,L)]
        for g0,g1 in gaps:
            n=[]
            for a,b in cuts:
                if g1<=a or g0>=b: n.append((a,b)); continue
                if g0>a:n.append((a,g0))
                if g1<b:n.append((g1,b))
            cuts=n
        for a,b in cuts:
            p=a; first=True
            while p<b-1e-6:
                l=min(b-p,2 if (first and par) else 4)
                if 0<b-p-l<1: l=b-p
                cc=c if isinstance(c,str) else s.r.choice(c)
                if axis=='x': s.box(x0+p,y,z0,l,h,1,cc)
                else: s.box(x0,y,z0+p,1,h,l,cc)
                p+=l; first=False
    def walls(s,x0,y,z0,w,d,n,c,op={},trim='white',door='brown',shutter=None):
        """op: side f/b/l/r -> [(start,width,course0,course1,kind)]; kind w window, d door, o open, g big glass."""
        for i in range(n):
            yy=y+i*H; odd=i%2
            for side in 'fblr':
                L=w if side in 'fb' else d
                full=(side in 'fb')!=bool(odd)
                a=0 if full else 1; LL=L-2*a
                g=[(o[0]-a,o[0]+o[1]-a) for o in op.get(side,[]) if o[2]<=i<o[3]]
                if side=='f': s.run(x0+a,yy,z0+d-1,LL,'x',H,c,odd,g)
                if side=='b': s.run(x0+a,yy,z0,LL,'x',H,c,odd,g)
                if side=='l': s.run(x0,yy,z0+a,LL,'z',H,c,odd,g)
                if side=='r': s.run(x0+w-1,yy,z0+a,LL,'z',H,c,odd,g)
        for side,os in op.items():
            for o in os: s.opening(side,x0,y,z0,w,d,o,trim,door,shutter)
    def opening(s,side,x0,y,z0,w,d,o,trim,door,shutter):
        st,ow,c0,c1,k=o; y0=y+c0*H; h=(c1-c0)*H
        def put(a,yy,depth,ln,hh,th,c,mat=PLA):
            # a: along wall, depth: outward offset of the piece centre from the wall centre
            if side=='f': s.add(TILE,x0+a+ln/2,yy,z0+d-.5+depth,ln,hh,th,c,0,mat)
            if side=='b': s.add(TILE,x0+a+ln/2,yy,z0+.5-depth,ln,hh,th,c,0,mat)
            if side=='l': s.add(TILE,x0+.5-depth,yy,z0+a+ln/2,th,hh,ln,c,0,mat)
            if side=='r': s.add(TILE,x0+w-.5+depth,yy,z0+a+ln/2,th,hh,ln,c,0,mat)
        if k in 'wg':
            f=.16
            put(st+f,y0+f,.12,ow-2*f,h-2*f,.12,'glass',WIN)
            put(st,y0,.22,ow,f,.5,trim); put(st,y0+h-f,.22,ow,f,.44,trim)
            put(st,y0+f,.22,f,h-2*f,.44,trim); put(st+ow-f,y0+f,.22,f,h-2*f,.44,trim)
            if ow>=2:
                for m in range(1,int(ow) if k=='w' else int(ow/2)): 
                    q=m if k=='w' else m*2
                    put(st+q-.05,y0+f,.2,.1,h-2*f,.2,trim)
            if k=='w' and h>1.3: put(st+f,y0+h*.5-.05,.2,ow-2*f,.1,.2,trim)
            if shutter:
                put(st-.55,y0,.56,.5,h,.14,shutter); put(st+ow+.05,y0,.56,.5,h,.14,shutter)
        if k=='d':
            put(st,y0,.1,ow,h,.4,door)
            put(st+.12,y0+h*.12,.32,ow-.24,h*.32,.1,door); put(st+.12,y0+h*.54,.32,ow-.24,h*.36,.1,door)
            put(st+ow-.32,y0+h*.46,.42,.14,.14,.16,'yellow',MET)
        if k=='G': # garage / roller door
            n=5
            for i in range(n): put(st,y0+h*i/n,.15,ow,h/n-.03,.24,door)
    def gable(s,x0,y,z0,w,d,c,wall,axis='x',end=None,cap=None):
        """Ridge along axis; slope bricks step in 1 stud per course."""
        span=d if axis=='x' else w; L=w if axis=='x' else d; n=int(span//2)
        for i in range(n):
            yy=y+i*H; p=0
            while p<L:
                l=min(4 if (i%2==0 or p>0) else 2,L-p)
                cc=c if isinstance(c,str) else s.r.choice(c)
                if axis=='x':
                    s.add(SLOPE,x0+p+l/2,yy,z0+i+.5,l,H,1,cc,2); s.add(SLOPE,x0+p+l/2,yy,z0+d-i-.5,l,H,1,cc,0)
                else:
                    s.add(SLOPE,x0+i+.5,yy,z0+p+l/2,1,H,l,cc,3); s.add(SLOPE,x0+w-i-.5,yy,z0+p+l/2,1,H,l,cc,1)
                p+=l
            m=span-2*i-2
            if m>0:
                for e in (.5,L-1.5):
                    if axis=='x': s.run(x0+e,yy,z0+i+1,m,'z',H,wall,i%2)
                    else: s.run(x0+i+1,yy,z0+e,m,'x',H,wall,i%2)
        yy=y+n*H; odd=span-2*n
        cw=odd if odd>0 else .5; p=0
        while p<L:
            l=min(4,L-p); cc=cap or (c if isinstance(c,str) else c[0])
            if axis=='x': s.tile(x0+p,yy-(0 if odd else .12),z0+d/2-cw/2,l,.3,cw,cc)
            else: s.tile(x0+w/2-cw/2,yy-(0 if odd else .12),z0+p,cw,.3,l,cc)
            p+=l
        return yy
    def parapet(s,x0,y,z0,w,d,c,h=P):
        s.run(x0,y,z0,w,'x',h,c,0); s.run(x0,y,z0+d-1,w,'x',h,c,0); s.run(x0,y,z0+1,d-2,'z',h,c,1); s.run(x0+w-1,y,z0+1,d-2,'z',h,c,1)
    def bush(s,x,z,c='green',y=0,k=1):
        s.cyl(x,y,z,.45*k,.55*k,c); s.cone(x,y+.55*k,z,.42*k,.5*k,c)
    def tree(s,x,z,k=1,y=0,c='green',kind='oak'):
        if kind=='pine':
            s.cyl(x,y,z,.3*k,1.0*k,'brown'); yy=y+.9*k
            for r,h in((1.5,1.5),(1.18,1.35),(.82,1.25),(.46,1.1)): s.cone(x,yy,z,r*k,h*k,c); yy+=h*k*.62
        else:
            s.cyl(x,y,z,.32*k,1.9*k,'brown')
            o=s.r.random()*6
            import math
            for i in range(4): s.cyl(x+.62*k*math.cos(o+i*1.571),y+(1.7+.25*(i%2))*k,z+.62*k*math.sin(o+i*1.571),.8*k,1.0*k,c)
            s.cyl(x,y+2.5*k,z,1.0*k,.9*k,c); s.cyl(x,y+3.3*k,z,.6*k,.6*k,c)
    def flower(s,x,z,c,y=0): s.cyl(x,y,z,.07,.5,'green'); s.cyl(x,y+.45,z,.24,.18,c)
    def lamp(s,x,z,era='new'):
        s.cyl(x,0,z,.22,.3,'black'); s.cyl(x,.3,z,.09,3.0,'black'); s.cyl(x,3.3,z,.2,.4,'lamp',LAMP); s.cone(x,3.7,z,.3,.25,'black')
    def fence(s,x0,z0,L,axis,c='white'):
        for i in range(int(L)+1):
            (s.tile(x0+i-.1,0,z0-.1,.2,1.0,.2,c) if axis=='x' else s.tile(x0-.1,0,z0+i-.1,.2,1.0,.2,c))
        for yy in(.35,.7): (s.tile(x0,yy,z0-.05,L,.14,.1,c) if axis=='x' else s.tile(x0-.05,yy,z0,.1,.14,L,c))
    def spinner(s,x,y,z,kind): s.spin=[x,y,z,kind]

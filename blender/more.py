"""Transport: stops, railway stations, trains, trams. Names lose their "more_" when the game loads them.
Stations: the road is at +z, the track runs along x=0 out over the sea at -z."""
import math
from kit import *
from town import tpl
from life import legs, bench, barrel, beast
ST={'':('red','cream','sblue','tan'),'uz':('azure','white','turq','sand'),'us':('dgreen','cream','dgray','lbrick'),'uk':('red','white','dblue','lbrick')}
def nm(n,e,r): return f"more_{n+'_' if n else ''}{e}_{r}"
def track(b,z0,z1,y):
    k=z0
    while k<z1-.01: b.tile(-1.35,y,k,2.7,.14,.42,'dbrown'); k+=.95
    for x in(-.85,.7): b.tile(x,y+.14,z0,.15,.18,z1-z0,'steel',MET)
def ground(b,c='lgray',s=8): b.slab(-s/2+.1,0,-s/2+.1,s-.2,s-.2,c,.3,n=2.6 if s==8 else 3.16)
for n,(c1,c2,roof,wall) in ST.items():
    @tpl(nm(n,'old','stop'))
    def _(b,c1=c1,c2=c2,wall=wall,n=n): # coach post: a small office and a covered stand
        ground(b,'dtan'); b.walls(-3.4,.3,-3,4,3.4,2,wall if wall!='tan' else ['tan','dtan'],{'f':[(1,1,0,2,'d'),(2.4,1,0.6,1.6,'w')]},trim=c2,door='brown'); b.gable(-3.6,2.7,-3.2,4.4,3.8,'dorange' if n!='uz' else 'sand',wall,'x')
        legs(b,1.2,-2.8,2.4,2.6,2.6,'dbrown',.3); b.tile(1,2.9,-3,2.8,.18,3,'brown'); b.tile(1.3,.3,-2.6,2.2,.6,.6,'straw'); b.tile(1.5,.9,-2.5,1.8,.4,.5,'straw')
        b.cyl(3.2,.3,2.9,.1,2.9,'dbrown'); b.tile(2.3,2.4,2.84,1.8,.75,.14,c1); b.tile(2.5,2.6,2.98,1.4,.3,.04,c2); barrel(b,-2.9,1.6); b.lamp(-3.3,3.2)
    @tpl(nm(n,'new','stop'))
    def _(b,c1=c1,c2=c2,roof=roof): # tram stop
        ground(b,'lgray'); b.tile(-3.8,.3,1.2,7.6,.35,2.6,'white'); b.tile(-3.8,.66,3.5,7.6,.04,.25,'yellow')
        for x in(-3,2.8): b.tile(x,.65,1.5,.2,2.9,.2,'steel',MET)
        b.tile(-3,1.0,1.55,6,2.1,.1,'glass',WAT); b.tile(-3.6,3.55,1.0,7.2,.22,2.4,roof); b.tile(-3.4,3.77,1.2,6.8,.1,2,c1); b.tile(-1.8,1.05,1.75,3.6,.12,.5,'brown')
        b.tile(3.3,.65,1.4,.16,3.4,.16,'black'); b.tile(2.85,3.6,1.3,1.05,1.05,.18,c1); b.tile(3.05,3.8,1.48,.65,.65,.05,c2)
        for x in(-3,-1,1,3): b.bush(x,-2.6,'green',.3,.9)
        b.tile(-3.2,.3,-1.4,2.2,.5,.6,'brown'); b.tile(1,.3,-1.4,2.2,.5,.6,'brown')
    @tpl(nm(n,'new','stopb'))
    def _(b,c1=c1,c2=c2,wall=wall,n=n): # metro entrance
        ground(b,'stone' if n=='uz' else 'lgray')
        for i in range(6): b.tile(-1.6,.02+.045*(5-i),.9-i*.55,3.2,.04+.0*i,.5,'dgray')
        for x in(-2.0,1.7): b.tile(x,.3,-2.6,.3,1.1,5.6,wall if wall!='sand' else 'white'); b.tile(x-.05,1.4,-2.6,.4,.12,5.6,c1)
        b.tile(-2.0,.3,-2.9,4,1.1,.3,wall if wall!='sand' else 'white'); b.tile(-1.5,.31,-2.4,3,.03,3.2,'black')
        for x in(-2.1,1.8):
            for z in(-2.8,2.5): b.tile(x,.3,z,.3,3.1,.3,'steel',MET)
        b.tile(-2.5,3.4,-3.2,5,.24,6.4,ST[n][2]); b.tile(-2.3,3.64,-3,4.6,.12,6,c1)
        b.tile(-1.9,2.5,2.78,3.8,.8,.16,c1); b.tile(-1.6,2.7,2.94,3.2,.4,.05,'lamp',LAMP)
        for x in(-2.9,2.9): b.cyl(x,.3,2.9,.1,2.6,'black'); b.ball(x,3.15,2.9,.32,'lamp' if n!='us' else 'lamp',LAMP)
        b.tile(3.0,.3,-3.2,.16,4.6,.16,'black'); b.tile(2.4,4.3,-3.3,1.35,1.35,.3,c1); b.tile(2.6,4.75,-3.0,.95,.4,.06,c2)
        for x in(-3.3,3.3): b.bush(x,-.6,'green',.3,1)
    def station(b,old,c1=c1,c2=c2,roof=roof,wall=wall,n=n):
        w=(wall if old or wall=='lbrick' else 'white'); ground(b,'dtan' if old else 'lgray',16)
        # hall towards the road
        ops={'f':[(1,2,.4,2.4,'w'),(4.4,3.2,0,2.2,'d'),(9,2,.4,2.4,'w')]}; b.walls(-6,.3,2.2,12,4.6,3,w,ops,trim=c2,door='brown' if old else 'dblue')
        if old: b.gable(-6.4,3.9,1.9,12.8,5.2,'dgray' if n!='uz' else 'sand',w,'x'); b.box(-1.4,3.9,4.6,2.8,4.4,2.6,w); b.cone(0,8.3,5.9,2.1,2.2,roof if n!='uz' else 'turq'); b.tile(-.8,6.1,7.2,1.6,1.6,.1,'white'); b.tile(-.06,6.8,7.3,.12,.75,.05,'black'); b.tile(-.06,6.8,7.3,.5,.12,.05,'black')
        else: b.tile(-6.6,3.9,1.6,13.2,.4,5.8,roof); b.tile(-6.2,4.3,2,12.4,.3,5,c1); b.tile(-4,2.75,6.9,8,.7,.2,c1); b.tile(-3.4,2.95,7.1,6.8,.3,.06,'lamp',LAMP); b.box(4.2,4.6,3,1.6,4,1.6,w); b.tile(4.35,6.7,4.6,1.3,1.3,.1,'white'); b.tile(4.95,7.3,4.7,.1,.6,.05,'black')
        # platforms, track, train shed
        for x in(-6.2,2.2): b.slab(x,.3,-7.8,4,9.6,'stone' if old else 'white',.7,n=2); 
        for x in(-2.35,2.2): b.tile(x,1.0,-7.8,.15,.04,9.6,'yellow')
        track(b,-7.9,1.6,.3); b.tile(-1.4,.3,1.4,2.8,1.2,.4,'red'); 
        for x in(-4.4,4.2):
            for z in(-7.2,-3.6,0): b.tile(x,1.0,z,.24,3.9,.24,'dgreen' if old else 'steel',PLA if old else MET)
        for i in range(5): z=-7.7+i*1.9; b.tile(-6.2,4.9,z,4.1,.18,1.8,roof if i%2 else (c2 if old else 'glass'),PLA if (i%2 or old) else WAT); b.tile(2.1,4.9,z,4.1,.18,1.8,roof if i%2 else (c2 if old else 'glass'),PLA if (i%2 or old) else WAT)
        for x in(-5.2,4.0): b.tile(x,1.0,-4.6,.5,.5,2,'brown'); b.tile(x,1.0,-1.6,.5,.5,1.6,'brown')
    tpl(nm(n,'old','rail'),2)(lambda b,f=station:f(b,True)); tpl(nm(n,'new','rail'),2)(lambda b,f=station:f(b,False))
@tpl('more_old_x_viaduct')
def _(b): # 8 long, deck at the height of the platform foot
    for x in(-2,0): b.tile(x,-.1,-4,2,.4,4,'stone'); b.tile(x,-.1,0,2,.4,4,'lgray')
    for x in(-2.1,1.9): b.tile(x,.3,-4,.2,.5,8,'dtan')
    b.box(-1.7,-7,-1.1,3.4,6.6,2.2,'stone'); b.box(-2.1,-.6,-1.6,4.2,.5,3.2,'dtan'); track(b,-4,4,.3)
for q in range(1): 
    b0=__import__('town').T['more_old_x_viaduct']; b1=Build('more_new_x_viaduct',1); b1.b=[list(x) for x in b0.b]; __import__('town').T['more_new_x_viaduct']=b1
def wheels(b,zs,r=.42,c='black'):
    for z in zs:
        for x in(-.8,.8): b.add(CYL,x,0,z,2*r,2*r,.16,c,5)
@tpl('more_old_x_loco')
def _(b): # faces +z, 6.4 long
    wheels(b,(-2.2,-.9,.4),.55,'dred'); wheels(b,(1.7,2.5),.34,'black'); b.tile(-1,.6,-3.1,2,.3,6,'black'); b.add(CYL,0,.95,.9,1.5,1.5,3.8,'dgreen',4); b.add(CYL,0,.9,2.7,1.6,1.6,.3,'black',4); b.cyl(0,2.3,2.2,.26,1.1,'black'); b.cyl(0,3.3,2.2,.38,.22,'black'); b.cyl(0,2.35,1,.3,.5,'yellow',MET); b.cyl(0,2.35,0,.24,.35,'yellow',MET)
    b.box(-1.15,.9,-2.9,2.3,2.3,2,'dgreen'); b.tile(-.8,2.1,-.88,.6,.7,.05,'glass',WAT); b.tile(.2,2.1,-.88,.6,.7,.05,'glass',WAT); b.tile(-1.35,3.2,-3.1,2.7,.2,2.4,'dred'); b.tile(-1,.35,3,2,.4,.25,'red'); b.cyl(0,1.4,2.95,.18,.2,'lamp',LAMP)
def car(b,body,roof,trim,nz=3.1,win='glass'):
    wheels(b,(-nz+1,nz-1),.4); b.tile(-1.1,.55,-nz,2.2,.3,2*nz,'black'); b.tile(-1.15,.85,-nz+.05,2.3,1.0,2*nz-.1,body); b.tile(-1.12,1.85,-nz+.05,2.24,.95,2*nz-.1,trim); 
    for i in range(5): z=-nz+.45+i*(2*nz-.9)/5; [b.tile(x,1.95,z,.06,.72,(2*nz-.9)/5-.3,win,WIN) for x in(-1.17,1.11)]
    b.tile(-1.2,2.8,-nz,2.4,.25,2*nz,roof); b.tile(-.7,3.05,-nz+.3,1.4,.16,2*nz-.6,roof)
tpl('more_old_x_wagon')(lambda b:car(b,'dred','dgray','cream'))
@tpl('more_new_x_loco')
def _(b):
    car(b,'white','lgray','azure'); 
    for i,(w,h,d) in enumerate(((2.1,1.9,.5),(1.8,1.5,.45),(1.4,1.0,.4))): b.tile(-w/2,.6,3.05+i*.42,w,h,d,'white')
    b.tile(-.9,2.0,3.02,1.8,.7,.3,'glass',WAT); b.tile(-.8,.95,4.0,.35,.25,.1,'lamp',LAMP); b.tile(.45,.95,4.0,.35,.25,.1,'lamp',LAMP)
tpl('more_new_x_wagon')(lambda b:car(b,'white','lgray','azure'))
@tpl('more_new_x_tram')
def _(b): # two joined cars, faces +z, 7 long
    for z0 in(-3.5,.1):
        b.tile(-1,.3,z0,2,1.0,3.4,'paint',PAINT); b.tile(-.97,1.3,z0,1.94,.95,3.4,'white'); [b.tile(x,1.38,z0+.25+i*1.05,.05,.75,.85,'glass',WIN) for x in(-1.0,.95) for i in range(3)]; b.tile(-1.02,2.25,z0-.02,2.04,.22,3.44,'lgray')
        for x in(-.8,.8): b.add(CYL,x,.05,z0+1.7,.6,.6,.14,'black',5)
    b.tile(-.8,.4,-.12,1.6,1.8,.24,'dgray'); b.tile(-.85,1.35,3.48,1.7,.8,.08,'glass',WAT); b.tile(-.8,.6,3.5,.35,.2,.06,'lamp',LAMP); b.tile(.45,.6,3.5,.35,.2,.06,'lamp',LAMP); b.tile(-.8,.6,-3.56,.3,.2,.06,'red'); b.tile(.5,.6,-3.56,.3,.2,.06,'red')
    b.tile(-.05,2.47,1.2,.1,.8,.1,'black'); b.tile(-.6,3.2,1.15,1.2,.08,.2,'black')
@tpl('more_old_x_coach')
def _(b):
    for x in(-.95,.95): b.add(CYL,x,0,-2.1,1.3,1.3,.14,'dorange',5); b.add(CYL,x,0,-.3,1.0,1.0,.14,'dorange',5)
    b.tile(-.8,.7,-2.7,1.6,1.5,2.4,'paint',PAINT); b.tile(-.84,1.35,-2.1,.05,.6,1.1,'glass',WAT); b.tile(.8,1.35,-2.1,.05,.6,1.1,'glass',WAT); b.tile(-.9,2.2,-2.8,1.8,.16,2.6,'black'); b.tile(-.6,2.36,-2.4,1.2,.4,1.2,'brown'); b.tile(-.7,1.1,-.3,1.4,.12,.6,'brown'); b.cone(0,1.2,0,.3,.85,'dblue'); b.ball(0,2.2,0,.24,'nougat'); b.cyl(0,2.3,0,.3,.24,'black')
    n0=len(b.b); beast(b,'dorange','dbrown',.8,1.5)
    for q in b.b[n0:]: q[3]+=1.9
@tpl('more_new_x_rail')
def _(b): # from the middle of a road tile to its +z side
    for x in(-1.75,-.95,.85,1.65): b.tile(x,.2,0,.1,.045,4,'steel',MET)
@tpl('more_new_x_sandbags')
def _(b):
    for i in range(3):
        for j in range(5-i): b.tile(-2.4+j+i*.5,i*.42,-.4,.94,.42,.8,('tan','sand','dtan')[(i+j)%3])

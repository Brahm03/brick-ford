"""Uzbekistan. Old: mud brick, carved wooden columns and blue tiles, after Bukhara and Khiva. New: Tashkent."""
import math
from kit import *
from town import tpl,tower
from wonders import flag
MUD=['sand','sand','mud','tan']; TILES=('turq','blue','white','azure')
def dome(b,x,y,z,r,c,drum=.8,ribs=0,dc='sand',tip=True):
    if drum: b.cyl(x,y,z,r,drum,dc); y+=drum
    b.ball(x,y+r*.12,z,r,c)
    for k in range(ribs): a=2*math.pi*k/ribs; b.cyl(x+r*.93*math.cos(a),y,z+r*.93*math.sin(a),.16,r*.72,'azure' if k%2 else c)
    if tip: b.cyl(x,y+r*1.1,z,.09,.9,'yellow',MET); b.ball(x,y+r*1.1+1,z,.17,'yellow',MET)
def band(b,x0,y,z,w,h=.5,cols=TILES,n=None,axis='x'):
    n=n or max(1,round(w)); s=w/n
    for k in range(n): (b.tile(x0+k*s,y,z,s,h,.12,cols[k%len(cols)]) if axis=='x' else b.tile(z,y,x0+k*s,.12,h,s,cols[k%len(cols)]))
def portal(b,x0,y,z,w,h,c='sand',deep=1.4,niche='blue'):
    """Tall gate with a pointed arch, front face at z."""
    p=max(.7,w*.17); b.tile(x0,y,z-deep,p,h,deep,c); b.tile(x0+w-p,y,z-deep,p,h,deep,c); top=max(.8,h*.17); b.tile(x0,y+h-top,z-deep,w,top,deep,c)
    iw=w-2*p; b.tile(x0+p,y,z-deep,iw,h-top,.3,niche); ah=iw*.55
    b.add(SLOPE,x0+p+iw/4,y+h-top-ah,z-deep/2,iw/2,0,0,c) if False else None
    for k in range(4): # stepped shoulders make the pointed arch
        t=(k+1)/4; ww=iw/2*t*t; yy=y+h-top-ah+ah*k/4
        b.tile(x0+p,yy,z-deep+.3,ww,ah/4,deep-.3,c); b.tile(x0+w-p-ww,yy,z-deep+.3,ww,ah/4,deep-.3,c)
    m=max(4,round(w*1.3))
    band(b,x0,y+h-top*.75,z,w,top*.5,n=m)
    for xx in(x0+.12,x0+w-p+.12):
        for k in range(int(h/1.1)-1): b.tile(xx,y+.4+k*1.1,z,p-.24,.8,.1,TILES[(k)%3])
    b.tile(x0+p+iw*.3,y,z-deep+.3,iw*.4,h*.32,.12,'brown'); b.tile(x0+p+iw*.5-.04,y,z-deep+.42,.08,h*.32,.04,'yellow',MET)
def column(b,x,y,z,h,c='brown'): b.cyl(x,y,z,.3,.3,'lgray'); b.cone(x,y+.3,z,.26,h-.9,c); b.cyl(x,y+h-.62,z,.2,.26,'dorange'); b.tile(x-.36,y+h-.36,z-.36,.72,.36,.72,c)
def minaret(b,x,y,z,h,r,c='sand',cap='turq'):
    n=int(h/1.5); 
    for k in range(n): rr=r*(1-.3*k/n); b.cyl(x,y+k*h/n,z,rr,h/n,TILES[(k//2)%2] if k%3==2 else c)
    y+=h; b.cyl(x,y,z,r*.95,.4,'tan'); 
    for k in range(6): a=k*math.pi/3; b.tile(x+r*.62*math.cos(a)-.1,y+.4,z+r*.62*math.sin(a)-.1,.2,1.1,.2,'tan')
    b.cyl(x,y+1.5,z,r*.9,.3,'tan'); b.ball(x,y+1.9,z,r*.72,cap)
def flat(b,x0,y,z0,w,d,c='mud',logs=True):
    b.slab(x0-.15,y,z0-.15,w+.3,d+.3,c,.35,n=4)
    if logs:
        for k in range(int(w)): b.tile(x0+k+.35,y-.3,z0+d,.3,.28,.35,'dbrown')
    b.parapet(x0,y+.35,z0,w,d,c)
def tapchan(b,x,z,y=.2,c='red'): 
    for dx in(-.9,.75):
        for dz in(-.75,.6): b.tile(x+dx,y,z+dz,.16,.55,.16,'brown')
    b.tile(x-1,y+.55,z-.85,2,.16,1.7,'dorange'); b.tile(x-.9,y+.71,z-.75,1.8,.1,1.5,c); b.tile(x-.35,y+.81,z-.3,.7,.22,.6,'brown'); b.cyl(x,y+1.03,z,.14,.2,'blue'); b.tile(x-1,y+.71,z-.95,2,.5,.12,'dorange')
def vine(b,x0,z0,w,d,y=2.7,g=.2):
    for x in(x0,x0+w-.16):
        for z in(z0,z0+d-.16): b.tile(x,g,z,.16,y,.16,'brown')
    for k in range(int(w)): b.tile(x0+k,y+g,z0,.86,.16,d,'green' if k%2 else 'dgreen')
    for k in range(int(w)): b.cyl(x0+k+.5,y+g-.5,z0+d*(.3+.4*(k%2)),.16,.5,'dred' if k%2 else 'lime')
# ---- old ----
@tpl('uz_old_home1a')
def _(b): # house with a columned porch
    b.slab(-3.8,0,-3.8,7.6,7.6,'mud',.2); y=.2
    b.walls(-3.5,y,-3.5,7,5,3,MUD,{'f':[(1,1,0,2,'d'),(3,1,1,2,'w'),(5,1,1,2,'w')],'l':[(2,1,1,2,'w')]},'brown','dblue')
    for x in(-3.1,-1,1,3.1): column(b,x,y,2.9,3*H)
    b.slab(-3.6,y+3*H-.02,-3.6,7.2,7,'dorange',.3); flat(b,-3.5,y+3*H+.28,-3.5,7,5,'sand'); tapchan(b,1.7,2.4); b.cyl(-3.2,y,3.5,.3,.7,'dorange'); b.bush(-2.2,3.6)
@tpl('uz_old_home1b')
def _(b): # walled courtyard with a vine
    b.slab(-3.9,0,-3.9,7.8,7.8,'sand',.2); y=.2
    b.walls(-3.8,y,-3.8,7.6,4,3,MUD,{'f':[(1,1,0,2,'d'),(3,2,1,2,'w'),(6,1,1,2,'w')]},'brown','brown'); flat(b,-3.8,y+3*H,-3.8,7.6,4,'mud')
    b.run(-3.8,y,.2,3.6,'z',H,MUD,0); b.run(2.8,y,.2,3.6,'z',H,MUD,1); b.run(-3.8,y+H,.2,3.6,'z',.4,'mud',0); b.run(2.8,y+H,.2,3.6,'z',.4,'mud',0)
    b.run(-2.8,y,2.8,1.7,'x',H,MUD,0); b.run(1.1,y,2.8,1.7,'x',H,MUD,0); b.tile(-1.2,y,2.9,.35,2.6,.8,'sand'); b.tile(.85,y,2.9,.35,2.6,.8,'sand'); b.tile(-1.3,y+2.6,2.85,2.6,.4,.9,'mud'); b.tile(-.85,y,3.3,.82,2.3,.16,'turq'); b.tile(.03,y,3.3,.82,2.3,.16,'turq')
    vine(b,-2.6,.4,4.2,2.2); b.cyl(2.1,y,1.2,.4,.5,'lgray')
@tpl('uz_old_home2a')
def _(b): # upper room juts out over the street
    b.slab(-3.5,0,-3.5,7,7,'mud',.2); y=.2
    b.walls(-3,y,-3,6,6,3,MUD,{'f':[(1,1,0,2,'d'),(4,1,1,2,'w')],'l':[(2,1,1,2,'w')]},'brown','brown'); y+=3*H
    for k in range(5): b.tile(-3+k*1.4,y-.35,2.6,.3,.35,1.3,'dbrown')
    b.slab(-3.5,y,-3.2,7,7,'dorange',.3); y+=.3
    b.walls(-3.5,y,-3.2,7,5,3,MUD,{'f':[(1,2,0,2,'w'),(4,2,0,2,'w')],'l':[(1,1,1,2,'w'),(3,1,1,2,'w')],'r':[(1,1,1,2,'w'),(3,1,1,2,'w')]},'brown')
    for x in(-3.2,-1.1,1.1,3.2): column(b,x,y,3.3,3*H,'dorange')
    b.tile(-3.4,y+.7,3.45,6.8,.16,.16,'dbrown'); 
    for k in range(9): b.tile(-3.35+k*.82,y,3.47,.12,.75,.12,'dbrown')
    b.slab(-3.6,y+3*H,-3.3,7.2,7.1,'dorange',.3); flat(b,-3.5,y+3*H+.3,-3.2,7,7,'sand',False); b.cyl(-2.8,.2,3.5,.35,.8,'dorange')
@tpl('uz_old_home2b')
def _(b): # merchant house with a tiled band
    b.slab(-3.5,0,-3.5,7,7,'stone',.2); y=.2
    b.walls(-3.5,y,-3.5,7,6,6,MUD,{'f':[(1,1,1,2,'w'),(5,1,1,2,'w'),(1,1,3,5,'w'),(5,1,3,5,'w')],'l':[(1,1,3,5,'w'),(4,1,3,5,'w')],'r':[(1,1,3,5,'w'),(4,1,3,5,'w')]},'white')
    portal(b,-1.4,y,3.2,2.8,6*H+.9,'sand',.65); band(b,-3.5,y+2.45*H,2.5,2,.6); band(b,1.5,y+2.45*H,2.5,2,.6)
    flat(b,-3.5,y+6*H,-3.5,7,6,'sand',False); dome(b,-1.6,y+6*H+.6,-1.4,1.1,'turq',.4); b.bush(-3,3.3); b.bush(3,3.3)
@tpl('uz_old_home3a')
def _(b): # great house, two-storey porch on tall carved columns
    b.slab(-4,0,-4,8,8,'stone',.3); y=.3
    b.walls(-4,y,-4,8,5,8,MUD,{'f':[(1,1,0,2,'d'),(3,2,0,2,'w'),(6,1,0,2,'d'),(1,1,3,5,'w'),(3,2,3,5,'w'),(6,1,3,5,'w'),(1,1,6,7,'w'),(3,2,6,7,'w'),(6,1,6,7,'w')],'l':[(2,1,1,2,'w'),(2,1,4,5,'w'),(2,1,6,7,'w')],'r':[(2,1,1,2,'w'),(2,1,4,5,'w'),(2,1,6,7,'w')]},'white','dblue')
    for k in(2.35,5.35): band(b,-4,y+k*H,1,8,.55)
    for x in(-3.5,-1.2,1.2,3.5): column(b,x,y,3.3,8*H,'brown')
    y+=8*H; b.slab(-4.1,y,-4.1,8.2,8.2,'dorange',.35); band(b,-4.1,y,4.1,8.2,.35,('dorange','turq','yellow')); flat(b,-4,y+.35,-4,8,8,'sand',False)
    dome(b,0,y+.8,-1,1.9,'turq',.7,8); tapchan(b,-1.9,2.6,.3)
@tpl('uz_old_home3b')
def _(b): # caravan inn with three domes
    b.slab(-4,0,-4,8,8,'stone',.3); y=.3
    b.walls(-4,y,-4,8,7,7,MUD,{'f':[(1,1,1,2,'w'),(6,1,1,2,'w'),(1,1,4,6,'w'),(6,1,4,6,'w')],'l':[(1,1,1,2,'w'),(4,1,1,2,'w'),(1,1,4,6,'w'),(4,1,4,6,'w')],'r':[(1,1,1,2,'w'),(4,1,1,2,'w'),(1,1,4,6,'w'),(4,1,4,6,'w')],'b':[(2,1,4,6,'w'),(5,1,4,6,'w')]},'white')
    portal(b,-1.8,y,3.9,3.6,7*H+1.6,'sand',1.1); band(b,-4,y+3*H,3,2.2,.6); band(b,1.8,y+3*H,3,2.2,.6)
    flat(b,-4,y+7*H,-4,8,7,'sand',False); yy=y+7*H+.75; dome(b,-2.1,yy,-1.2,1.4,'sand',.3); dome(b,2.1,yy,-1.2,1.4,'sand',.3); dome(b,0,yy,-1.6,1.5,'turq',1.0,8)
@tpl('uz_old_shop')
def _(b): # trading dome
    b.slab(-4,0,-4,8,8,'mud',.2); y=.2
    for x in(-3.8,1.8):
        for z in(-3.8,1.8): b.tile(x,y,z,2,3.6,2,'sand'); dome(b,x+1,y+4.4,z+1,.95,'sand',.2,tip=False)
    b.slab(-3.9,y+3.6,-3.9,7.8,7.8,'mud',.8,n=3.9); 
    for z in(3.8,-3.92): band(b,-3.9,y+3.75,z,7.8,.5)
    for x in(-3.92,3.8): band(b,-3.9,y+3.75,x,7.8,.5,axis='z')
    b.cyl(0,y+4.4,0,2.5,1,'sand'); b.ball(0,y+5.6,0,2.4,'sand'); b.cyl(0,y+7.8,0,.6,.7,'tan'); b.ball(0,y+8.6,0,.5,'turq')
    for i,(x,z,c) in enumerate(((-1.3,2.6,'lime'),(-.5,3,'yellow'),(.4,2.6,'lime'),(1.2,3,'orange'),(-.9,3.5,'yellow'),(.8,3.5,'green'))): b.ball(x,y+.36,z,.36,c)
    b.tile(2.2,y,3.75,1.3,2,.12,'dred'); b.tile(-3.5,y,3.75,1.3,2,.12,'blue')
@tpl('uz_old_work',2)
def _(b): # pottery with a beehive kiln
    b.slab(-7.5,0,-7.5,15,15,'mud',.2,n=5); y=.2
    b.walls(-7,y,-7,9,6,4,MUD,{'f':[(1,2,0,2,'d'),(4,1,1,2,'w'),(6,2,0,2,'d')],'r':[(2,1,1,2,'w')]},'brown','brown'); flat(b,-7,y+4*H,-7,9,6,'sand')
    for i in range(6): r=2.6-.36*i-.02*i*i; b.cyl(4.6,y+i*1.1,-3.8,r,1.1,'lbrick' if i%2 else 'mud')
    b.cyl(4.6,y+6.6,-3.8,.55,1.2,'dgray'); b.tile(3.9,y,-1.4,1.4,1.7,.5,'black'); b.tile(4.2,y+.1,-1,.8,.4,.3,'orange',LAMP)
    for j in range(3): # drying shelves
        z=1+j*2.1; 
        for x in(-6.6,-.6): b.tile(x,y,z,.2,2.3,1.2,'dbrown')
        for q in(.5,1.4,2.3): b.tile(-6.6,y+q,z,6.2,.14,1.2,'dorange')
        for k in range(6):
            for q in(.64,1.54): b.cyl(-5.9+k,y+q,z+.6,.32,.5 if q<1 else .2,('turq','blue','white','azure')[(k+j+int(q))%4])
    for i,(x,z) in enumerate(((2,1.4),(3.2,2.2),(4.6,1.6),(6,2.4),(2.6,3.8),(4.2,4.2),(5.8,4.6))): b.cyl(x,y,z,.55,.7,'dorange'); b.cyl(x,y+.7,z,.36,.5,('turq','dorange','blue')[i%3])
    b.tree(6.4,-6.4,.9); tapchan(b,4.4,6.2)
@tpl('uz_old_workb',2)
def _(b): # silk dyers
    b.slab(-7.5,0,-7.5,15,15,'sand',.2,n=5); y=.2
    b.walls(-7,y,-7,14,5,4,MUD,{'f':[(1,1,0,2,'d'),(3,2,1,2,'w'),(6,2,0,2,'d'),(9,2,1,2,'w'),(12,1,0,2,'d')]},'brown','turq'); flat(b,-7,y+4*H,-7,14,5,'mud'); band(b,-7,y+3.3*H,-2,14,.5)
    for x in(-2,3): dome(b,x,y+4*H+.75,-4.5,1.3,'sand',.3,tip=False)
    for j,z in enumerate((.4,2.2,4)): # drying lines
        for x in(-6.5,-.1,6.3): b.tile(x,y,z,.2,3.6,.2,'dbrown')
        b.tile(-6.5,y+3.5,z+.04,13,.1,.1,'dbrown')
        for k in range(8):
            if k==4 and j%2: continue
            c=(('dred','yellow','green'),('blue','white','pink'),('orange','dblue','lime'))[(k+j)%3]
            for q in range(3): b.tile(-6.1+k*1.6,y+.9+q*.87,z+.03,1.25,.85,.12,c[q])
    for x,c in((-5.6,'blue'),(-3.4,'dred'),(-1.2,'yellow'),(1,'green')): b.cyl(x,y,6.2,.85,.9,'dgray'); b.cyl(x,y+.86,6.2,.7,.08,c)
    b.tree(5.4,6.2,.8,0,'lime')
@tpl('uz_old_tavern')
def _(b): # teahouse by a pool
    b.slab(-4,0,-4,8,8,'stone',.2); y=.2
    b.walls(-3.6,y,-3.8,7.2,2.6,3,MUD,{'f':[(1,1,0,2,'d'),(3,1,1,2,'w'),(5,1,1,2,'w')]},'brown','turq')
    for x in(-3.3,-1.1,1.1,3.3): column(b,x,y,1.4,3*H,'dorange')
    b.slab(-3.9,y+3*H,-3.9,7.8,5.9,'dorange',.35); band(b,-3.9,y+3*H,2,7.8,.35,('turq','yellow','dorange')); b.slab(-3.6,y+3*H+.35,-3.6,7.2,5.2,'mud',.3)
    tapchan(b,-2.1,.1); tapchan(b,.6,.1,.2,'blue'); b.cyl(3,y,-.4,.3,.6,'steel',MET); b.cyl(3,y+.6,-.4,.18,.5,'steel',MET)
    b.tile(-3.4,y,2.3,4.6,.3,1.5,'lgray'); b.tile(-3.2,y+.2,2.45,4.2,.16,1.2,'water',WAT); b.tree(2.8,3,.72)
@tpl('uz_old_school',2)
def _(b): # madrasa around a courtyard
    b.slab(-7.5,0,-7.5,15,15,'stone',.2,n=5); y=.2
    for x0,z0,w,d in((-7.2,-7.2,14.4,3.6),(-7.2,-3.6,3.6,7.2),(3.6,-3.6,3.6,7.2),(-7.2,3.6,14.4,3.4)):
        b.slab(x0,y,z0,w,d,'sand',4.8,n=3.6); b.slab(x0-.05,y+4.8,z0-.05,w+.1,d+.1,'mud',.35,n=3.6)
    def cells(x0,z,n,step,axis,s):
        for k in range(n):
            for q in(.5,2.8):
                if axis=='x': b.tile(x0+k*step,y+q,z,1.1,1.6,.12,'dblue'); b.tile(x0+k*step+.25,y+q,z+(.08*s),.6,1.1,.1,'brown')
                else: b.tile(z,y+q,x0+k*step,.12,1.6,1.1,'dblue'); b.tile(z+.08*s,y+q,x0+k*step+.25,.1,1.1,.6,'brown')
    cells(-6.7,7,3,1.6,'x',1); cells(2.5,7,3,1.6,'x',1); cells(-6.2,7.2,8,1.6,'z',1); cells(-6.2,-7.32,8,1.6,'z',-1); cells(-2.6,-3.6,1,1.6,'x',1); cells(1.5,-3.6,1,1.6,'x',1)
    for x in(-7.2,2.4): band(b,x,y+4.1,7,4.8,.5)
    portal(b,-2.4,y,7.65,4.8,8.6,'sand',.62); portal(b,-1.4,y,-3.4,2.8,6.4,'sand',.7)
    for x in(-5.4,5.4): dome(b,x,y+5.1,5.2,1.55,'turq',.8,8)
    dome(b,0,y+5.1,-5.4,1.6,'turq',.5); b.cyl(0,.2,0,1.3,.4,'lgray'); b.cyl(0,.5,0,1.05,.16,'water',WAT); b.tree(-2.2,-1.6,.6); b.tree(2.2,1.8,.6,0,'lime')
@tpl('uz_old_landmark',2)
def _(b): # great madrasa: portal, ribbed dome, minarets
    b.slab(-7.6,0,-7.6,15.2,15.2,'stone',.3,n=3.8); y=.3
    b.slab(-6.4,y,-6.6,12.8,9.4,'sand',9.2,n=3.2); b.slab(-6.5,y+9.2,-6.7,13,9.6,'mud',.4,n=3.25)
    for x in(-6.2,-5,4.1,5.3):
        for q in(.8,4.7): b.tile(x-.05,y+q,2.8,.95,3,.12,'blue'); b.tile(x+.2,y+q,2.9,.45,2.2,.1,'white')
    band(b,-6.4,y+8.1,2.8,3.2,.7); band(b,3.2,y+8.1,2.8,3.2,.7)
    for s in(-6.52,6.4):
        band(b,-6.6,y+8.1,s,9.4,.7,axis='z')
        for k in range(5): b.tile(s,y+1.6,-6+k*1.8,.12,4.6,1,'blue' if k%2 else 'turq')
    b.tile(-3.6,y,2.7,1,14.4,2.1,'sand'); b.tile(2.6,y,2.7,1,14.4,2.1,'sand'); portal(b,-3.6,y,4.8,7.2,14.4,'sand',1.9,'blue')
    b.cyl(0,y+9.6,-2.2,3.3,2.8,'sand'); 
    for k in range(20): a=k*math.pi/10; b.tile(3.32*math.cos(a)-.3,y+10.6,-2.2+3.32*math.sin(a)-.3,.6,1.3,.6,TILES[k%3])
    b.ball(0,y+12.9,-2.2,3.35,'turq')
    for k in range(16): a=k*math.pi/8; b.cyl(3.08*math.cos(a),y+12.2,-2.2+3.08*math.sin(a),.34,2.2,'azure' if k%2 else 'turq')
    b.cyl(0,y+16.2,-2.2,.12,1.8,'yellow',MET); b.ball(0,y+18,-2.2,.28,'yellow',MET)
    for x in(-6.3,6.3): minaret(b,x,y,5,17,1.15)
    for x in(-6.4,6.4): b.tree(x,7,.5)
@tpl('uz_old_wonder',2)
def _(b): # royal fortress with a stout blue minaret
    b.slab(-7.6,0,-7.6,15.2,15.2,'sand',.2,n=3.8); y=.2
    for i in range(5): # leaning walls
        e=6.7-.16*i
        for x0,z0,w,d in((-e,e-1.3,2*e,1.3),(-e,-e,2*e,1.3),(-e,-e+1.3,1.3,2*e-2.6),(e-1.3,-e+1.3,1.3,2*e-2.6)): b.slab(x0,y+i*H,z0,w,d,('mud','sand')[i%2],H,n=3.4)
    for k in range(13):
        q=-6+k
        for z in(5.1,-5.9):
            b.tile(q-.32,y+5*H,z,.64,.9,.8,'sand')
        for x in(5.1,-5.9): b.tile(x,y+5*H,q-.32,.8,.9,.64,'sand')
    for x,z in((-6,6),(6,6),(-6,-6),(6,-6),(-6,0),(6,0),(0,-6)):
        for i in range(6): b.cyl(x,y+i*H,z,1.55-.12*i,H,('mud','sand')[i%2])
        b.cyl(x,y+6*H,z,1.05,.5,'sand')
    for x in(-2.2,2.2):
        for i in range(8): b.cyl(x,y+i*H,6.6,1.25-.05*i,H,('sand','tan')[i%2])
        b.cyl(x,y+8*H,6.6,1.1,.4,'tan'); b.ball(x,y+8*H+.6,6.6,.85,'turq')
    portal(b,-1.4,y,7,2.8,7.6,'sand',1); b.tile(-1.6,y+7.6,5.2,3.2,1.2,1.4,'dorange'); flag(b,0,y+8.8,5.9,2,'turq')
    for i in range(10): b.cyl(-1.6,y+i*1.15,-1.8,2.5-.09*i,1.15,('turq','white','blue','turq','green','turq','azure','white','turq','blue')[i])
    b.cyl(-1.6,y+11.5,-1.8,1.6,.3,'white')
    b.walls(1.6,y,-4.4,3.4,4,6,MUD,{'f':[(1,1,4,6,'w')],'r':[(1,1,4,6,'w')]},'white'); flat(b,1.6,y+6*H,-4.4,3.4,4,'sand',False); dome(b,3.3,y+6*H+.6,-2.4,1.2,'turq',.5); b.tree(2.6,2.4,.8)
@tpl('uz_old_safety')
def _(b): # brick watch minaret
    b.slab(-3,0,-3,6,6,'stone',.3); b.slab(-2.4,.3,-2.4,4.8,4.8,'mud',1.2,n=2.4); minaret(b,0,1.5,0,13.5,1.9,'sand','turq'); b.tile(-.6,1.5,1.75,1.2,2.1,.3,'brown'); b.add(SLOPE,0,.3,3.1,1.6,1.2,1.4,'stone',0); b.cyl(0,15.3,0,.3,.5,'yellow',MET)
@tpl('uz_old_park')
def _(b): # hauz: stepped pool under trees
    b.slab(-4,0,-4,8,8,'stone',.2); b.slab(-2.6,.2,-2.6,5.2,5.2,'lgray',.35,n=2.6); b.slab(-2.1,.55,-2.1,4.2,4.2,'stone',.2,n=2.1); b.tile(-1.7,.6,-1.7,3.4,.24,3.4,'water',WAT); b.cyl(0,.6,0,.4,1,'lgray'); b.cyl(0,1.6,0,.7,.2,'turq'); b.cyl(0,1.8,0,.12,.8,'water',WAT)
    b.tree(-3.1,-3.1,.75); b.tree(3.1,-3.1,.75,0,'lime'); b.tree(3.1,3.1,.7); tapchan(b,-2.6,3.1)
@tpl('uz_old_water')
def _(b): # sardoba: domed cistern
    b.slab(-3.6,0,-3.6,7.2,7.2,'mud',.2); b.cyl(0,.2,-.6,3,1.6,'sand')
    for i in range(5): b.cyl(0,1.8+i*.62,-.6,2.75*math.cos(i*.3),.62,('sand','mud')[i%2])
    b.cyl(0,4.9,-.6,.55,.5,'tan'); portal(b,-1.3,.2,3.2,2.6,3.6,'sand',1.4); b.tile(-.6,.2,3.2,1.2,.16,.6,'water',WAT); b.cyl(2.5,.2,2.8,.3,.6,'dorange'); b.cyl(3.1,.2,2.2,.24,.5,'dorange')
# ---- new ----
def fence(b,x0,z,w,c='lgray'): b.tile(x0,.2,z,w,1.5,.3,c); b.tile(x0-.05,1.7,z-.05,w+.1,.16,.4,'dgray')
@tpl('uz_new_home1a')
def _(b): # mahalla house behind big gates
    b.slab(-3.9,0,-3.9,7.8,7.8,'lgray',.2); y=.2
    b.walls(-3.8,y,-3.8,7.6,4.4,3,['cream','tan','cream'],{'f':[(1,2,1,2,'w'),(5,1,0,2,'d')],'l':[(1,2,1,2,'w')],'r':[(1,2,1,2,'w')]},'white','brown'); b.gable(-4,y+3*H,-4.2,8,5.2,['sgreen','sgreen','dgreen'],'cream','x')
    fence(b,-3.8,3.4,3.1,'cream'); fence(b,2.4,3.4,1.4,'cream'); b.tile(-.8,y,3.3,.3,2.7,.5,'cream'); b.tile(2.2,y,3.3,.3,2.7,.5,'cream'); b.tile(-.9,y+2.7,3.2,3.5,.3,.7,'dgray')
    for x in(-.5,.86): b.tile(x,y,3.45,1.32,2.5,.16,'blue'); b.tile(x+.2,y+.4,3.6,.92,1.7,.06,'yellow',MET); b.tile(x+.32,y+.52,3.62,.68,1.46,.07,'blue')
    vine(b,-3.6,.9,3.4,2.2); b.tree(3.1,1.8,.5,.2,'lime')
@tpl('uz_new_home1b')
def _(b): # newer two-storey family house
    b.slab(-3.9,0,-3.9,7.8,7.8,'stone',.2); y=.2
    b.walls(-3.4,y,-3.6,6.8,5,5,['stone','tan','stone'],{'f':[(1,1,0,2,'d'),(3,3,0,2,'g'),(1,1,3,5,'w'),(4,1,3,5,'w')],'l':[(1,1,1,2,'w'),(3,1,1,2,'w'),(2,1,3,5,'w')],'r':[(1,1,1,2,'w'),(3,1,1,2,'w'),(2,1,3,5,'w')]},'white','brown')
    for x in(-1,2.9): b.cyl(x,y,2,.24,5*H,'white')
    b.slab(-1.4,y+2.6*H,1.2,4.8,1.3,'white',.3); b.slab(-3.7,y+5*H,-3.9,7.4,6.6,'white',.35); 
    for i in range(3): b.slab(-3.4+i*.9,y+5*H+.35+i*.6,-3.6+i*.9,6.8-i*1.8,6-i*1.8,'dred' if i%2==0 else 'red',.6)
    fence(b,-3.8,3.4,2.2,'stone'); fence(b,1.6,3.4,2.2,'stone'); b.tile(-1.4,y,3.45,2.8,2.1,.16,'dgray'); b.bush(-3,2.5); b.bush(3,2.7,'lime')
def panel(b,x0,z0,w,d,y,n,wall,trim,motif,balcony='turq'):
    """Prefabricated block with ornament panels."""
    m=int(w//2)
    for k in range(n):
        b.slab(x0,y,z0,w,d,trim,.25,n=4); y+=.25
        b.tile(x0+.1,y,z0+.1,w-.2,2.3,d-.2,wall if k%2 else 'white')
        for i in range(m):
            x=x0+(i+.5)*w/m
            for z,s in((z0+d-.1,1),(z0-.02,-1)):
                if (i+k*0)%3==1 and s>0: b.tile(x-.8,y,z,1.6,.9,.75,balcony); b.tile(x-.7,y+.9,z,1.4,1.3,.14,'glass',WIN); b.tile(x-.85,y+2.2,z,1.7,.12,.8,trim)
                else: b.tile(x-.5,y+.6,z,1,1.25,.14,'glass',WIN); b.tile(x-.6,y+.45,z,1.2,.14,.22,'white')
            if i<m-1: b.tile(x0+(i+1)*w/m-.16,y,z0+d-.1,.32,2.3,.16,motif[k%len(motif)])
        for x,s in((x0-.02,-1),(x0+w-.1,1)): # mosaic end wall
            for q in range(3): b.tile(x,y+.15+q*.72,z0+d*.24+((q+k)%2)*.3,.13,.66,d*.44,motif[(q+k)%len(motif)])
        y+=2.3
    return y
@tpl('uz_new_home2a')
def _(b): # four-storey block with mosaic
    b.slab(-3.9,0,-3.7,7.8,7.4,'lgray',.2); y=panel(b,-3.8,-3,7.6,5.2,.2,4,'cream','lgray',('blue','turq','yellow')); b.slab(-3.9,y,-3.1,7.8,5.4,'dgray',.35); b.box(-1,y+.35,-1.4,2,1.2,2,'lgray')
    for x in(-2.4,1.4): b.tile(x,.2,2.2,1,2,.3,'brown'); b.tile(x-.3,2.3,2.1,1.6,.16,1,'lgray')
    b.tree(-3.2,3.2,.5); b.tree(0,3.3,.5,0,'lime'); b.tree(3.2,3.2,.5)
@tpl('uz_new_home2b')
def _(b):
    b.slab(-3.9,0,-3.7,7.8,7.4,'stone',.2); y=panel(b,-3.6,-3.2,7.2,5.4,.2,5,'stone','white',('lbrick','white','turq'),'lbrick'); b.slab(-3.7,y,-3.3,7.4,5.6,'lbrick',.4); 
    for k in range(6): b.tile(-3.4+k*1.2,y+.4,2,.8,.7,.16,'white')
    b.tile(-.7,.2,2.2,1.4,2.1,.3,'brown'); b.tile(-1.2,2.4,2.1,2.4,.2,1.2,'white'); b.tree(-3,3.3,.5,0,'lime'); b.tree(3,3.3,.5)
def lattice(b,x0,z,w,y,h,c='white',nx=6,ny=2,t=.14,s=1):
    """Sun screen: a woven star pattern in relief."""
    for i in range(nx+1): b.tile(x0+i*w/nx-.05,y,z,.1,h,t,c)
    for j in range(ny+1): b.tile(x0,y+j*h/ny-.05,z,w,.1,t,c)
    for i in range(nx):
        for j in range(ny):
            if (i+j)%2==0: b.tile(x0+(i+.28)*w/nx,y+(j+.28)*h/ny,z,w/nx*.44,h/ny*.44,t,c)
@tpl('uz_new_home3a')
def _(b): # nine storeys behind sun screens
    b.slab(-4,0,-4,8,8,'lgray',.2); y=.2; b.tile(-3.7,y,-3,7.4,2.6,5.6,'stone'); 
    for k in range(4): b.tile(-3.3+k*1.8,y+.3,2.55,1.3,1.8,.14,'glass',WIN)
    y+=2.6
    for k in range(8):
        b.slab(-3.8,y,-3.1,7.6,5.8,'white',.25,n=3.8); y+=.25; b.tile(-3.6,y,-2.9,7.2,2.2,5.4,'cream')
        for i in range(4): b.tile(-3.4+i*1.8,y+.35,2.42,1.3,1.4,.14,'glass',WIN); b.tile(-3.4+i*1.8,y+.35,-3.0,1.3,1.4,.14,'glass',WIN)
        lattice(b,-3.7,2.75,3.6,y,2.2,'white',4,2); lattice(b,.1,2.75,3.6,y,2.2,'white',4,2)
        for x in(-3.74,3.6): b.tile(x,y+.3,-1.6,.14,1.6,2.8,('turq','blue')[k%2]); b.tile(x-.03,y+.75,-.6,.2,.7,.8,'yellow')
        y+=2.2
    b.slab(-3.9,y,-3.2,7.8,6,'lgray',.4,n=3.9); b.box(-1.4,y+.4,-1.4,2.8,1.2,2.4,'white'); b.cyl(2.6,y+.4,-1.6,.08,2.6,'black'); b.tree(-3.2,3.4,.5); b.tree(3.2,3.4,.5,0,'lime')
@tpl('uz_new_home3b')
def _(b): # Tashkent City apartments: pale stone, arches, glass
    b.slab(-4,0,-4,8,8,'stone',.2); y=.2
    for i in range(4):
        x=-3.7+i*1.95; b.tile(x,y,2.2,.4,3.6,.9,'cream'); b.tile(x+.4,y+3,2.2,1.55,.6,.9,'cream') if i<3 else None
    b.tile(3.3,y,2.2,.4,3.6,.9,'cream'); b.tile(-3.6,y,-3.2,7.2,3.6,5.2,'dblue'); b.tile(-3.4,y+.2,1.9,6.8,2.9,.2,'glass',WIN); y=tower(b,-3.7,-3.3,7.4,6.4,y+3.6,9,'cream',glass='sky')
    b.slab(-3.7,y,-3.3,7.4,6.4,'cream',.4,n=3.7); y=tower(b,-2.7,-2.4,5.4,4.4,y+.4,2,'cream',glass='sky'); b.slab(-2.9,y,-2.6,5.8,4.8,'white',.4,n=2.9); dome(b,0,y+.4,-.2,1.5,'turq',.5)
    b.tree(-3.3,3.5,.45); b.tree(3.3,3.5,.45)
@tpl('uz_new_shop')
def _(b): # bazaar under the great blue dome
    b.slab(-4,0,-4,8,8,'lgray',.2); y=.2; b.cyl(0,y,-.4,3.5,2.6,'white')
    for k in range(16): a=k*math.pi/8; b.tile(3.5*math.cos(a)-.17,y,-.4+3.5*math.sin(a)-.17,.34,3,.34,'stone')
    b.cyl(0,y+2.6,-.4,3.75,.5,'turq')
    for i in range(5): r=3.6*math.cos(i*.3); b.cyl(0,y+3.1+i*.62,-.4,r,.62,('turq','azure')[i%2])
    for k in range(14): a=k*math.pi/7; b.tile(3.62*math.cos(a)-.2,y+2.65,-.4+3.62*math.sin(a)-.2,.4,.9,.4,('white','blue')[k%2])
    b.cyl(0,y+6.2,-.4,1,.6,'white'); b.ball(0,y+7.1,-.4,.6,'turq'); b.tile(-1,y,2.9,2,2.2,.5,'dblue')
    for i,(x,c) in enumerate(((-3.6,'red'),(-2,'green'),(1.1,'orange'),(2.7,'blue'))):
        for q in range(3): b.add(SLOPE,x+.2+q*.4,y+1.7,3.3,.4,.5,1.2,c if q%2==0 else 'white',0)
        b.tile(x,y,3,1.2,.8,.7,'dorange'); [b.ball(x+.25+q*.36,y+.95,3.3,.2,('lime','yellow','red','orange')[(i+q)%4]) for q in range(3)]
@tpl('uz_new_work',2)
def _(b): # car plant
    b.slab(-7.6,0,-7.6,15.2,15.2,'dgray',.2,n=3.8); y=.2
    b.walls(-7.2,y,-7.2,14.4,8,5,['white','lgray','white'],{'f':[(1,3,0,3,'G'),(5,3,0,3,'G'),(9,2,0,2,'d'),(1,3,3,4,'g'),(5,3,3,4,'g'),(9,4,3,4,'g')],'l':[(1,5,2,4,'g')],'r':[(1,5,2,4,'g')]},'blue','azure')
    y+=5*H; b.slab(-7.3,y,-7.3,14.6,8.2,'blue',.4,n=3.65)
    for k in range(4): b.add(SLOPE,-5.4+k*3.6,y+.4,-3.2,3.5,1.5,7.4,'white',3); b.tile(-3.75+k*3.6,y+.55,-6.7,.14,1.2,7,'glass',WIN)
    b.tile(-2.2,y-1.2,.86,4.6,1,.16,'blue'); b.cyl(6.2,.2,-6.2,.6,11,'lgray'); b.cyl(6.2,8,-6.2,.66,1,'red')
    for i in range(4): # new cars in rows
        for j in range(3):
            x=-6.4+i*2.3; z=2.2+j*1.9; c=('white','white','lgray','white','dred')[(i*2+j)%5]; b.tile(x,.36,z,1.9,.45,1.05,c); b.tile(x+.4,.8,z+.08,1,.38,.9,'black'); 
            for q in(.25,1.35): b.tile(x+q,.2,z-.04,.35,.35,1.13,'black')
    b.tile(4.2,.2,2.4,.3,4.5,.3,'steel',MET); b.tile(3.2,4.3,2.3,2.4,1.5,.5,'blue'); fence(b,4,6.9,3.2,'lgray'); b.tree(6.4,4.6,.8); b.tree(6.2,1.9,.7,0,'lime')
@tpl('uz_new_workb',2)
def _(b): # cotton mill
    b.slab(-7.6,0,-7.6,15.2,15.2,'lgray',.2,n=3.8); y=.2
    b.walls(-7.2,y,-7.2,11,9,6,['lbrick','lbrick','dorange'],{'f':[(1,2,1,3,'g'),(4,2,0,3,'G'),(8,2,1,3,'g'),(1,2,4,5,'g'),(4,2,4,5,'g'),(8,2,4,5,'g')],'l':[(1,2,1,3,'g'),(5,2,1,3,'g'),(1,2,4,5,'g'),(5,2,4,5,'g')],'b':[(1,2,4,5,'g'),(4,2,4,5,'g'),(7,2,4,5,'g')]},'white','turq')
    y+=6*H; b.slab(-7.3,y,-7.3,11.2,9.2,'white',.4,n=3.75); band(b,-7.2,y-.8,1.8,11,.6,('turq','white','blue')); b.gable(-7.2,y+.4,-7,11,4,'sgreen','white','x'); b.gable(-7.2,y+.4,-2.4,11,4,'sgreen','white','x')
    for i in range(3): # silos
        z=-5.8+i*3.1
        for q in range(5): b.cyl(5.6,.2+q*1.8,z,1.35,1.8,('white','lgray')[q%2])
        b.cone(5.6,9.2,z,1.4,1.3,'steel',MET)
    for i in range(4): # cotton bales
        for j in range(3):
            for q in range(2 if (i+j)%3 else 3): b.tile(-6.6+i*1.75,.2+q*.95,3+j*1.35,1.5,.9,1.15,'white'); b.tile(-6.0+i*1.75,.2+q*.95,2.98+j*1.35,.16,.92,1.19,'brown')
    b.tree(6.2,4.4,.8); b.tree(3.4,6.4,.7,0,'lime'); b.box(2,.2,3.4,1.6,1.6,2.8,'blue'); b.box(2,.2,6.2,1.6,1.1,.8,'white')
@tpl('uz_new_tavern')
def _(b): # plov house with cauldrons outside
    b.slab(-4,0,-4,8,8,'stone',.2); y=.2
    b.walls(-3.7,y,-3.8,7.4,4.6,3,['cream','white','cream'],{'f':[(1,2,0,2,'g'),(3.2,1,0,2,'d'),(5,2,0,2,'g')],'l':[(1,2,1,2,'g')],'r':[(1,2,1,2,'g')]},'brown','brown'); band(b,-3.7,y+2.55*H,.8,7.4,.6)
    b.slab(-3.9,y+3*H,-4,7.8,5,'dorange',.35); 
    for i in range(3): b.slab(-3.5+i*.9,y+3*H+.35+i*.55,-3.7+i*.75,7-i*1.8,4.4-i*1.5,'turq',.55)
    for x in(-2.9,-1.1,.7): b.cyl(x,y,2.2,.75,.7,'lbrick'); b.cyl(x,y+.7,2.2,.72,.4,'black'); b.cyl(x,y+1.06,2.2,.56,.1,'orange')
    b.cyl(2.7,y,2.1,.1,2.7,'white'); b.cone(2.7,2.7,2.1,1.3,.7,'turq'); b.cyl(2.7,.9,2.1,.6,.12,'white'); tapchan(b,2.6,3.2) if False else None
    for x in(-2.4,0,2.4): b.cyl(x,y,3.5,.5,.65,'white'); b.cyl(x-.7,y,3.5,.2,.45,'dorange'); b.cyl(x+.7,y,3.5,.2,.45,'dorange')
@tpl('uz_new_landmark',2)
def _(b): # grand hotel: a curved slab behind a lattice of stars
    b.slab(-7.6,0,-7.6,15.2,15.2,'stone',.3,n=3.8); y=.3; b.tile(-6.4,y,-1.5,12.8,3.4,5.6,'white'); 
    for k in range(6): b.tile(-6+k*2.05,y+.4,4.1,1.75,2.4,.16,'glass',WIN)
    b.slab(-6.8,y+3.4,-1.8,13.6,6.4,'white',.5,n=3.4); seg=[(-6.6,-1.1,2.6),(-4,-2.1,2.7),(-1.3,-2.6,2.6),(1.3,-2.1,2.7),(4,-1.1,2.6)]; y+=3.9
    for f in range(15):
        for n,(x,z,w) in enumerate(seg):
            z-=1.4; b.tile(x,y,z,w,1.75,3.4,'cream' if f%2 else 'stone'); b.tile(x+.14,y+.2,z+3.4,w-.28,1.35,.1,'glass',WIN); b.tile(x+.14,y+.2,z-.08,w-.28,1.35,.1,'glass',WIN)
            b.tile(x,y+1.62,z+3.4,w,.2,.6,'white')
            for q in range(4): b.tile(x+q*w/3.99-.05,y,z+3.75,.12,1.75,.14,'white')
            for q in range(3):
                if (q+f+n)%2: b.tile(x+(q+.22)*w/3,y+.5,z+3.75,w/3*.56,.62,.14,'white')
        for x in(-6.75,6.6): b.tile(x,y,-1.9,.16,1.75,2.2,'white')
        y+=1.82
    for n,(x,z,w) in enumerate(seg): b.tile(x,y,z-1.6,w,.5,4.4,'white')
    b.tile(-2.6,y+.5,-2.4,5.2,1.3,.3,'blue'); flag(b,-4.6,y+.5,-2,2.4,'turq'); flag(b,4.6,y+.5,-2,2.4,'turq',-1.2)
    for x in(-5.4,-1.8,1.8,5.4): b.tree(x,6.4,.62,.3,'green' if x<0 else 'lime')
    b.cyl(0,.3,6.2,1.05,.4,'lgray'); b.cyl(0,.66,6.2,.85,.12,'water',WAT); b.cyl(0,.7,6.2,.14,1.2,'water',WAT)
@tpl('uz_new_wonder',2)
def _(b): # television tower on three slanting legs
    b.slab(-7.6,0,-7.6,15.2,15.2,'lgray',.3,n=3.8); b.cyl(0,.3,0,5.6,.5,'stone'); b.cyl(0,.8,0,4.6,.5,'white')
    for k in range(3):
        a=k*2.0944+.52
        for i in range(17): t=i/16; r=5.2*(1-t)**1.35+.9; c,s=math.cos(a)*r,math.sin(a)*r; b.tile(c-.55*(1-.4*t),.8+i*1.5,s-.55*(1-.4*t),1.1*(1-.4*t),1.5,1.1*(1-.4*t),'white' if i%4 else 'lgray')
        if k<2 or True:
            for i in(4,8,12): t=i/16; r=5.2*(1-t)**1.35+.9; c,s=math.cos(a)*r,math.sin(a)*r; n=6; [b.tile(c*(1-q/n)-.18,.8+i*1.5,s*(1-q/n)-.18,.36,.36,.36,'steel',MET) for q in range(n)]
    for i in range(18): b.cyl(0,1.3+i*1.5,0,1.0-.018*i,1.5,'white' if i%3 else 'lgray')
    b.cyl(0,11.8,0,2.3,.5,'white'); b.cyl(0,12.3,0,2.5,1.1,'glass',WIN); b.cyl(0,13.4,0,2.6,.5,'red'); b.cyl(0,13.9,0,1.9,.9,'glass',WIN); b.cyl(0,14.8,0,2,.35,'white')
    b.cyl(0,26,0,1.7,.4,'white'); b.cyl(0,26.4,0,1.8,.8,'glass',WIN); b.cyl(0,27.2,0,1.6,.4,'red'); y=27.6
    for i in range(9): b.cyl(0,y,0,.72-.065*i,1.5,'red' if i%2==0 else 'white'); y+=1.5
    b.cyl(0,y,0,.09,2,'red'); b.ball(0,y+2.1,0,.24,'red',LAMP)
    b.walls(-3.2,.8,3.4,6.4,3.2,2,'white',{'f':[(1,4,0,2,'g')]},'azure'); b.slab(-3.6,.8+2*H,3.1,7.2,3.8,'turq',.35,n=3.6)
    for x,z in((-6.2,-6.2),(6.2,-6.2),(-6.4,6.2),(6.4,6.2),(-6.6,0),(6.6,0)): b.tree(x,z,.75,.3,'green' if x<0 else 'lime')
@tpl('uz_new_school',2)
def _(b): # school with a tiled gate
    b.slab(-7.6,0,-7.6,15.2,15.2,'lgray',.2,n=3.8); y=.2; w=[(1,2,1,2,'w'),(4,1,1,2,'w'),(9,1,1,2,'w'),(11,2,1,2,'w'),(1,2,4,5,'w'),(4,1,4,5,'w'),(9,1,4,5,'w'),(11,2,4,5,'w')]
    b.walls(-7,y,-6.8,14,6.4,6,['white','cream','white'],{'f':w,'b':w,'l':[(1,1,1,2,'w'),(4,1,1,2,'w'),(1,1,4,5,'w'),(4,1,4,5,'w')],'r':[(1,1,1,2,'w'),(4,1,1,2,'w'),(1,1,4,5,'w'),(4,1,4,5,'w')]},'lgray')
    band(b,-7,y+2.9*H,-.4,14,.7,('blue','turq','white')); b.slab(-7.2,y+6*H,-7,14.4,6.8,'turq',.4,n=3.6); portal(b,-2,y,.6,4,9,'white',1.1,'turq'); dome(b,0,y+6*H+.4,-3.4,1.5,'turq',.6)
    b.tile(-6.6,.2,1.8,6.4,.08,5,'green'); b.tile(-3.5,.27,1.8,.12,.03,5,'white')
    for z in(1.9,6.5): b.tile(-4.4,.2,z,.12,1.2,.12,'white'); b.tile(-2.5,.2,z,.12,1.2,.12,'white'); b.tile(-4.4,1.3,z,2,.12,.12,'white')
    flag(b,2.4,.2,3,5,'turq'); b.tree(4.6,2.4,.8); b.tree(6.2,5,.8,0,'lime'); b.tree(3.6,6,.7); b.tile(5,.2,4,1.6,.5,.5,'dorange')
@tpl('uz_new_park')
def _(b): # city square: plane trees and a fountain
    b.slab(-4,0,-4,8,8,'stone',.2); b.cyl(0,.2,0,2.4,.4,'lgray'); b.cyl(0,.54,0,2.1,.12,'water',WAT); b.cyl(0,.5,0,.9,.7,'white'); b.cyl(0,1.2,0,.18,1.6,'water',WAT); 
    for k in range(6): a=k*1.047; b.cyl(1.5*math.cos(a),.5,1.5*math.sin(a),.1,1,'water',WAT)
    for x in(-3,3):
        for z in(-3,3): b.slab(x-.9,.2,z-.9,1.8,1.8,'green',.16); b.tree(x,z,.72,.2,'green' if x*z>0 else 'lime')
    for x in(-1.2,1.2): b.tile(x-.6,.2,3.2,1.2,.5,.45,'dorange')
    for k in range(4): b.flower(-3.6+k*.35,1.4,('red','yellow')[k%2],.2); b.flower(2.6+k*.35,-1.4,('red','yellow')[k%2],.2)

# ---- streets and people ----
from extras import people,recolor_roads,poplar,bus,minivan
people(TPL=tpl,nat='uz',hat='doppi'); poplar(tpl,'uz')
recolor_roads('uz_old','old',{'lgray':'sand','dgray':'mud','dtan':'tan'}); recolor_roads('uz_new','new',{})
tpl('uz_new_bus')(lambda b:bus(b,'dgreen','white')); tpl('uz_new_van')(lambda b:minivan(b))

"""United States. Old: frontier town. New: suburbs, brick walk-ups and an art deco downtown."""
import math
from kit import *
from town import tpl,tower
from wonders import flag
from uz import band
import extras as X
def planks(b,x0,y,z0,w,h,d,c,op=(),cols=None):
    """Clapboard box: thin horizontal boards."""
    n=max(2,round(h/.6)); s=h/n
    for k in range(n): b.tile(x0+(.03 if k%2 else 0),y+k*s,z0+(.03 if k%2 else 0),w-(.06 if k%2 else 0),s,d-(.06 if k%2 else 0),(c if isinstance(c,str) else c[k%len(c)]))
    for side,a,yy,ww,hh,kind in op:
        z,s=(z0+d,1) if side=='f' else (z0-.16,-1)
        if side in 'fb':
            b.tile(x0+a-.12,y+yy-.12,z,ww+.24,hh+.24,.12,'white'); b.tile(x0+a,y+yy,z+.05,ww,hh,.12,'glass' if kind=='w' else kind,WIN if kind=='w' else PLA)
            if kind=='w': b.tile(x0+a+ww/2-.05,y+yy,z+.1,.1,hh,.1,'white'); b.tile(x0+a,y+yy+hh/2-.05,z+.1,ww,.1,.1,'white')
        else:
            x=x0+w if side=='r' else x0-.12
            b.tile(x,y+yy-.12,z0+a-.12,.12,hh+.24,ww+.24,'white'); b.tile(x+(.05 if side=='r' else -.05),y+yy,z0+a,.12,hh,ww,'glass',WIN)
def porch(b,x0,y,z0,w,d,h,c='white',roof='dgray',n=4,rail=True):
    b.slab(x0,y,z0,w,d,'dorange',.3,n=w/2)
    for k in range(n):
        x=x0+.1+k*(w-.4)/(n-1); b.tile(x,y+.3,z0+d-.3,.2,h-.3,.2,c)
        if rail and k<n-1 and k!=(n-2)//2: b.tile(x,y+1.0,z0+d-.27,(w-.4)/(n-1),.12,.14,c); [b.tile(x+.3+q*.45,y+.3,z0+d-.25,.1,.75,.1,c) for q in range(int((w-.4)/(n-1)/.45))]
    for k in range(int(w)): b.add(SLOPE,x0+k*w/int(w)+w/int(w)/2,y+h,z0+d/2,w/int(w),.8,d+.3,roof,0)
def usflag(b,x,z,h,y=.2):
    b.cyl(x,y,z,.1,h,'steel',MET); 
    for k in range(5): b.tile(x+.1,y+h-1.3+k*.24,z-.05,1.9,.24,.1,'red' if k%2==0 else 'white')
    b.tile(x+.1,y+h-.82,z-.07,.8,.72,.14,'dblue'); b.ball(x,y+h+.1,z,.16,'yellow',MET)
@tpl('us_old_home1a')
def _(b): # log cabin
    b.slab(-3.6,0,-3.6,7.2,7.2,'dtan',.2); y=.2
    for k in range(6):
        for z in(-3.2,1.2): b.add(CYL,0,y+k*.62,z,.68,.68,6.8,'brown' if k%2 else 'dorange',5)
        for x in(-2.9,2.9): b.add(CYL,x,y+k*.62+.1,-1,.68,.68,5,'dorange' if k%2 else 'brown',4)
    b.tile(-2.6,y,-2.9,5.2,3.6,3.9,'brown'); b.tile(-1.9,y,1.3,1.2,2.5,.4,'dbrown'); b.tile(.6,y+1.1,1.35,1.5,1.3,.32,'glass',WIN); b.tile(.5,y+1,1.4,1.7,.14,.4,'cream'); b.tile(.5,y+2.4,1.4,1.7,.14,.4,'cream')
    b.gable(-3.6,y+3.7,-4,7.2,6,['dbrown','brown','dbrown'],'brown','x'); b.box(2.6,y,-1.6,1,8.4,1.2,'dgray'); b.tile(2.5,y+8.4,-1.7,1.2,.3,1.4,'lgray')
    b.slab(-3.4,y+3.5,1.6,6.8,1.9,'dbrown',.25,n=3.4); [b.tile(x,y,3.1,.25,3.5,.25,'dorange') for x in(-3.2,-.1,3)]
    for k in range(3): b.add(CYL,-3+k*.55,y,2.4,.5,.5,1.2,'dorange',4)
    b.cyl(2.4,y,2.6,.35,.7,'dorange')
@tpl('us_old_home1b')
def _(b): # settler's clapboard house
    b.slab(-3.5,0,-3.4,7,6.8,'dgray',.3); y=.3
    planks(b,-3,y,-3,6,3.8,4.6,('white','cream'),[('f',2.4,0,1.2,2.5,'dgreen'),('f',.5,1,1.1,1.6,'w'),('f',4.4,1,1.1,1.6,'w'),('l',1.6,1,1.2,1.6,'w'),('r',1.6,1,1.2,1.6,'w')])
    b.gable(-3.4,y+3.8,-3.5,6.8,5.6,['dred','brown','dred'],'white','x'); b.box(-2.4,y+5,-1.4,1,3.4,1,'lbrick'); porch(b,-3,0,1.6,6,1.8,3,'white','dred'); X and b.fence(-3.7,3.8,2,'x','white'); b.fence(1.8,3.8,2,'x','white')
@tpl('us_old_home2a')
def _(b): # false-front house with a balcony
    b.slab(-3.6,0,-3.6,7.2,7.2,'dtan',.2); y=.2
    planks(b,-3.2,y,-3.4,6.4,7.2,5.2,('sgreen','sblue','sgreen'),[('l',1,1,1.1,1.6,'w'),('l',3,4.6,1.1,1.6,'w'),('r',1,1,1.1,1.6,'w'),('r',3,4.6,1.1,1.6,'w')]); b.tile(-3.4,y,1.8,6.8,8.8,.3,'cream')
    for x in(-2.7,1.5): b.tile(x,y+1,2.1,1.2,1.7,.12,'glass',WIN); b.tile(x-.1,y+.85,2.1,1.4,.15,.2,'white'); b.tile(x,y+4.8,2.1,1.2,1.7,.12,'glass',WIN); b.tile(x-.1,y+6.5,2.1,1.4,.2,.2,'brown')
    b.tile(-.6,y,2.1,1.2,2.5,.14,'dred'); b.tile(-.6,y+4.2,2.1,1.2,2.3,.14,'dred'); b.tile(-3.6,y+8.6,1.6,7.2,.4,.7,'brown'); b.tile(-1.4,y+9,1.75,2.8,.7,.35,'cream'); porch(b,-3.4,y-.1,2.1,6.8,1.7,3.6,'brown','brown',4,False)
    b.slab(-3.4,y+4,2.1,6.8,1.6,'brown',.18,n=3.4); b.tile(-3.4,y+4.9,3.55,6.8,.13,.13,'cream'); [b.tile(-3.4+k*.84,y+4.15,3.56,.1,.8,.1,'cream') for k in range(9)]
@tpl('us_old_home2b')
def _(b): # brick federal house
    b.slab(-3.6,0,-3.5,7.2,7,'lgray',.3); y=.3; w=[(1,1,1,2,'w'),(5,1,1,2,'w'),(1,1,4,5,'w'),(3,1,4,5,'w'),(5,1,4,5,'w')]
    b.walls(-3.5,y,-3.2,7,5.6,6,['lbrick','lbrick','dorange'],{'f':w+[(3,1,0,2,'d')],'b':w,'l':[(1,1,1,2,'w'),(3,1,1,2,'w'),(2,1,4,5,'w')],'r':[(1,1,1,2,'w'),(3,1,1,2,'w'),(2,1,4,5,'w')]},'white','dblue','dgreen')
    b.slab(-3.8,y+6*H,-3.5,7.6,6.2,'white',.3,n=3.8); b.gable(-3.7,y+6*H+.3,-3.4,7.4,6,['dgray','sblue','dgray'],'lbrick','x')
    for x in(-3.2,2.2): b.box(x,y+6*H+1.6,-1,1,3.2,1,'lbrick')
    for x in(-1,.75): b.cyl(x,y,2.9,.2,2.9,'white')
    b.tile(-1.3,y+2.9,2.3,2.6,.3,1.1,'white'); b.add(SLOPE,-.65,y+3.2,2.85,1.3,.7,1.1,'white',3); b.add(SLOPE,.65,y+3.2,2.85,1.3,.7,1.1,'white',1); b.slab(-1,.2,2.4,2,1.2,'stone',.3); b.bush(-2.6,3.1); b.bush(2.6,3.1)
def victorian(b,c1,c2,trim,roof):
    b.slab(-3.9,0,-3.9,7.8,7.8,'lgray',.3); y=.3
    planks(b,-3.2,y,-3.6,5.6,10.2,5.4,(c1,c1,c2),[('f',.6,1,1.2,1.9,'w'),('f',.6,4.7,1.2,1.9,'w'),('f',.6,8,1.2,1.5,'w'),('l',1,1,1.2,1.8,'w'),('l',3,4.7,1.2,1.8,'w'),('r',1,4.7,1.2,1.8,'w'),('b',1,1,1.2,1.8,'w'),('b',3,4.7,1.2,1.8,'w')])
    for yy in(3.6,7.2): b.tile(-3.35,y+yy,-3.75,5.9,.25,5.7,trim)
    b.gable(-3.6,y+10.2,-3.8,6.4,6,roof,c1,'z'); 
    for k in range(4): b.cyl(2.1,y+k*3.3,1.3,1.75,3.1,c1 if k%2==0 else c2); b.cyl(2.1,y+k*3.3+3.1,1.3,1.9,.2,trim)
    for k in range(4):
        for a in(.2,1.0,1.8): b.tile(2.1+1.66*math.cos(a)-.35,y+k*3.3+.9,1.3+1.66*math.sin(a)-.2,.7,1.5,.4,'glass',WIN)
    b.cone(2.1,y+13.2,1.3,2.1,4.2,roof[0]); b.cyl(2.1,y+17.3,1.3,.08,1.4,'yellow',MET); porch(b,-3.4,0,1.8,4,1.8,3.5,trim,roof[0],3); b.tile(-2,y,1.9,1.1,2.5,.14,'dgreen'); b.box(-2.4,y+11.4,-2.4,1,4.4,1,'lbrick'); b.bush(-3.4,3.7); b.bush(3.4,3.5)
tpl('us_old_home3a')(lambda b:victorian(b,'sgreen','sky','white',['dgray','sblue']))
tpl('us_old_home3b')(lambda b:victorian(b,'cream','pink','white',['dred','brown']))
@tpl('us_old_shop')
def _(b): # general store
    b.slab(-4,0,-4,8,8,'dtan',.2); y=.2; planks(b,-3.6,y,-3.8,7.2,4.6,5.4,('brown','dorange','brown')); b.gable(-3.6,y+4.6,-3.8,7.2,5,['dbrown','brown'],'brown','z'); b.tile(-3.8,y,1.5,7.6,7.4,.35,'dorange'); b.tile(-4,y+7.4,1.35,8,.35,.7,'cream')
    b.tile(-3,y+5.1,1.85,6,1.3,.12,'cream'); [b.tile(-2.6+k*.75,y+5.4,1.95,.5,.7,.06,'dred') for k in range(7)]
    for x in(-3.2,1): b.tile(x,y+.9,1.85,2.2,1.9,.12,'glass',WIN); b.tile(x-.1,y+.75,1.85,2.4,.15,.2,'cream')
    b.tile(-.7,y,1.85,1.4,2.7,.16,'dgreen'); porch(b,-3.8,y-.1,1.9,7.6,1.9,3.6,'cream','brown',5,False)
    for x,c in((-3.1,'dorange'),(-2.4,'brown'),(3,'dorange')): b.cyl(x,.5,3.1,.32,.8,c)
    b.tile(1.4,.5,2.6,1,.7,.8,'tan'); b.tile(1.6,1.2,2.7,.6,.4,.5,'yellow')
@tpl('us_old_work',2)
def _(b): # sawmill
    b.slab(-7.6,0,-7.6,15.2,15.2,'dtan',.2,n=3.8); y=.2
    planks(b,-7,y,-7,9,5,7,('brown','dorange','brown'),[('f',1,1.2,1.4,1.5,'w'),('f',5.8,0,2.4,3.4,'dbrown'),('l',2,1.2,1.4,1.5,'w')]); b.gable(-7.4,y+5,-7.4,9.8,8,['dgray','dgray','dorange'],'brown','x')
    for i in range(9): b.cyl(4,y+i*1.3,-5.4,.75-.03*i,1.3,'black' if i<8 else 'dgray')
    b.cyl(4,y+11.6,-5.4,.95,.5,'black'); b.add(CYL,4,y,-3.8,2.6,2.6,3.4,'dgray',4)
    for r,(n,z) in enumerate(((5,1.4),(4,1.4),(3,1.4))):
        for k in range(n): b.add(CYL,-6+k*1.15+r*.57,y+r*.98,3.8,1.1,1.1,5.6,('dorange','brown')[(k+r)%2],4); b.add(CYL,-6+k*1.15+r*.57,y+r*.98+.2,6.62,.7,.7,.06,'tan',4)
    for k in range(6): b.tile(.6,y+k*.36,1.4,3,.3,5,('tan','cream')[k%2])
    b.tile(4.6,y+1,1.2,2.4,.3,5.4,'dgray'); b.add(CYL,5.8,y+.7,3.6,2.4,2.4,.14,'steel',5,MET); [b.tile(x,y,z,.3,1,.3,'dbrown') for x in(4.7,6.6) for z in(1.4,6.2)]; b.tree(6.6,-6.6,.8,0,'dgreen','pine')
@tpl('us_old_workb',2)
def _(b): # textile mill with a water wheel
    b.slab(-7.6,0,-7.6,15.2,15.2,'stone',.2,n=3.8); y=.2; w=[(k,1,c,c+1,'w') for c in(1,4,7) for k in(1,3,5,7,9)]
    b.walls(-6.2,y,-6.8,11,7,9,['lbrick','dorange','lbrick'],{'f':[q for q in w if q[:3]!=(5,1,1)]+[(5,1,0,2,'d')],'b':w,'l':[(k,1,c,c+1,'w') for c in(1,4,7) for k in(1,3,5)],'r':[(k,1,c,c+1,'w') for c in(1,4,7) for k in(1,3,5)]},'white','dgreen')
    b.slab(-6.4,y+9*H,-7,11.4,7.4,'white',.3,n=3.8); b.gable(-6.4,y+9*H+.3,-7,11.4,7.4,['dgray','sblue'],'lbrick','x'); b.walls(-1.8,y,-.8,3,3,12,['lbrick','dorange'],{'f':[(1,1,3,5,'w'),(1,1,6,8,'w'),(1,1,9,11,'w')]},'white'); b.slab(-2,y+12*H,-1,3.4,3.4,'white',.3); b.cone(-.3,y+12*H+.3,.7,1.7,3,'sgreen'); b.ball(-.3,y+12*H+3.6,.7,.25,'yellow',MET)
    b.tile(5,.1,-7.5,2.5,.2,15,'water',WAT); b.add(CYL,6,.3,-3,5.4,5.4,1.3,'brown',5); b.add(CYL,6,.7,-3,4.6,4.6,1.5,'dorange',5)
    for k in range(12): a=k*math.pi/6; b.tile(5.15,3+2.7*math.sin(a)-.15,-3+2.7*math.cos(a)-.3,1.7,.3,.6,'dbrown')
    for k in range(4): b.box(-6+k*1.5,.2,4.6,1.2,1.2,1.2,('white','tan')[k%2])
    b.tree(-6.4,2.4,.8); b.tree(3.6,5.8,.9,0,'orange'); b.fence(-7.4,7.3,9,'x','brown')
@tpl('us_old_tavern')
def _(b): # saloon
    b.slab(-4,0,-4,8,8,'dtan',.2); y=.2; planks(b,-3.7,y,-3.8,7.4,7.4,5,('dred','dred','brown'),[('l',2,1,1.2,1.6,'w'),('r',2,1,1.2,1.6,'w')]); b.tile(-3.9,y,1.2,7.8,9.4,.35,'dred'); b.tile(-4,y+9.4,1,8,.4,.8,'yellow'); b.tile(-1.6,y+9.8,1.2,3.2,.9,.4,'dred')
    b.tile(-2.9,y+7.6,1.55,5.8,1.4,.14,'cream'); [b.tile(-2.4+k*.82,y+7.9,1.66,.52,.8,.07,'black') for k in range(6)]
    for x in(-3.2,1.8): b.tile(x,y+1,1.55,1.4,1.7,.12,'glass',WIN); b.tile(x,y+4.7,1.55,1.4,1.8,.12,'glass',WIN); b.tile(x-.1,y+4.55,1.55,1.6,.15,.22,'yellow')
    b.tile(-.8,y,1.5,1.6,2.9,.1,'black'); b.tile(-.75,y+.8,1.62,.7,1.2,.1,'dorange'); b.tile(.05,y+.8,1.62,.7,1.2,.1,'dorange'); porch(b,-3.8,y-.1,1.7,7.6,2,3.7,'cream','dred',5,False)
    b.slab(-3.8,y+4.1,1.7,7.6,1.8,'dorange',.18,n=3.8); b.tile(-3.8,y+5,3.35,7.6,.14,.14,'cream'); [b.tile(-3.75+k*.82,y+4.25,3.36,.12,.8,.12,'cream') for k in range(10)]; b.tile(1.4,.2,3.75,2.2,.12,.14,'brown'); b.cyl(-3.1,.5,3,.35,.8,'dorange')
@tpl('us_old_school',2)
def _(b): # little red schoolhouse
    b.slab(-7.6,0,-7.6,15.2,15.2,'green',.2,studs=True,n=3.8); y=.2
    planks(b,-4,y,-6.6,8,5.4,9,('red','red','dred'),[('l',1,1.3,1.3,2.4,'w'),('l',3.8,1.3,1.3,2.4,'w'),('l',6.6,1.3,1.3,2.4,'w'),('r',1,1.3,1.3,2.4,'w'),('r',3.8,1.3,1.3,2.4,'w'),('r',6.6,1.3,1.3,2.4,'w'),('f',1,1.3,1.2,2.4,'w'),('f',5.8,1.3,1.2,2.4,'w')]); b.gable(-4.4,y+5.4,-7,8.8,9.8,['dgray','sblue'],'red','z')
    b.slab(-1.5,y,2.4,3,2,'stone',.4); b.tile(-.9,y+.4,2.45,1.8,2.9,.16,'white'); b.tile(-.7,y+.4,2.55,.65,2.6,.12,'dgreen'); b.tile(.05,y+.4,2.55,.65,2.6,.12,'dgreen')
    planks(b,-1.5,y+7.6,-.6,3,2.8,3,('white','cream')); [b.tile(x,y+10.4,z,.4,2,.4,'white') for x in(-1.4,1) for z in(-.5,1.9)]; b.cone(0,y+10.9,.9,.62,.9,'yellow',MET); b.slab(-1.7,y+12.4,-.8,3.4,3.4,'white',.25); b.cone(0,y+12.65,.9,1.9,2.4,'dgray')
    usflag(b,5.4,3.6,7); b.fence(-7.2,7.2,5,'x','white'); b.fence(2.4,7.2,5,'x','white'); b.tree(-6,-5.6,1,0,'orange'); b.tree(6,-5.4,1); b.tree(-6,4,.9)
    for x in(-6.4,-4): b.tile(x,.2,0,.2,2.8,.2,'brown')
    b.tile(-6.5,2.9,0,2.8,.2,.2,'brown'); [b.tile(x,.9,.06,.06,2,.06,'black') for x in(-5.7,-4.8)]; b.tile(-5.8,.85,-.2,1.1,.1,.5,'dorange')
@tpl('us_old_landmark',2)
def _(b): # state capitol
    b.slab(-7.7,0,-7.7,15.4,15.4,'lgray',.3,n=3.85); y=.3; b.slab(-7.2,y,-5.4,14.4,9,'white',.7,n=3.6); y+=.7
    op=[(k,1,c,c+2,'w') for c in(1,4) for k in(1,3)]; 
    for x0 in(-7,2.6): b.walls(x0,y,-5,4.4,8,7,'white',{'f':[(k,1,c,c+2,'w') for c in(1,4) for k in(1,2.6)],'b':[(k,1,c,c+2,'w') for c in(1,4) for k in(1,2.6)],'l':[(k,1,c,c+2,'w') for c in(1,4) for k in(1,3,5)],'r':[(k,1,c,c+2,'w') for c in(1,4) for k in(1,3,5)]},'lgray')
    b.tile(-2.6,y,-4.6,5.2,7*H,7,'white'); b.slab(-7.2,y+7*H,-5.2,14.4,8.6,'white',.5,n=3.6); b.slab(-6.9,y+7*H+.5,-4.9,13.8,8,'lgray',.3,n=3.45)
    for i in range(5): b.slab(-3.6,.3+i*.3,6.4-i*.55,7.2,1.4,'stone',.3,n=3.6)
    for k in range(6): b.cyl(-2.9+k*1.16,y+.8,3.9,.36,5.9,'white'); b.tile(-3.3+k*1.16,y+.5,3.5,.8,.3,.8,'stone')
    b.slab(-3.5,y+6.7,2.2,7,2.4,'white',.7,n=3.5); 
    for i in range(3): b.tile(-3.4+i*1.1,y+7.4+i*.55,2.3,6.8-i*2.2,.55,2.2,'white')
    b.tile(-.8,y+.8,2.42,1.6,3.4,.2,'brown'); yy=y+7*H+.8; b.cyl(0,yy,-.9,3.6,1.2,'white')
    for k in range(14): a=k*math.pi/7; b.cyl(3.1*math.cos(a),yy+1.2,-.9+3.1*math.sin(a),.24,3.2,'white')
    b.cyl(0,yy+1.2,-.9,2.5,3.2,'lgray'); b.cyl(0,yy+4.4,-.9,3.5,.5,'white'); 
    for i in range(7): b.cyl(0,yy+4.9+i*.62,-.9,3.15*math.cos(i*.215),.62,('white','cream')[i%2])
    b.cyl(0,yy+9.2,-.9,.85,1.4,'white'); b.ball(0,yy+10.9,-.9,.8,'yellow',MET); b.cyl(0,yy+11.5,-.9,.1,1.6,'yellow',MET); usflag(b,-6.6,6.6,6,.3); usflag(b,5,6.6,6,.3); b.tree(-5.2,5.4,.7,.3); b.tree(4.2,5.4,.7,.3) if False else None
@tpl('us_old_wonder',2)
def _(b): # railway depot with a steam engine
    b.slab(-7.7,0,-7.7,15.4,15.4,'dtan',.2,n=3.85); y=.2
    planks(b,-6.6,y,-7,11,4.6,5.4,('yellow','cream','yellow'),[('f',1,1,1.3,1.9,'w'),('f',3.2,0,1.3,2.8,'dgreen'),('f',5.4,1,1.3,1.9,'w'),('f',7.6,0,1.3,2.8,'dgreen'),('l',1.8,1,1.3,1.9,'w'),('r',1.8,1,1.3,1.9,'w')]); b.gable(-7.2,y+4.6,-7.6,12.2,7,['dgreen','sgreen'],'cream','x')
    planks(b,3.4,y,-6.4,3,11.5,3,('cream','yellow'),[('f',.9,1.3,1.2,1.8,'w'),('f',.9,5,1.2,1.8,'w')]); b.cyl(4.9,y+9.6,-3.34,.02+.9,.1,'white') if False else None; b.add(CYL,4.9,y+8.7,-3.3,2.1,2.1,.2,'white',4); b.tile(4.83,y+9.7,-3.18,.14,.8,.08,'black'); b.tile(4.83,y+9.68,-3.18,.6,.14,.08,'black'); b.cone(4.9,y+11.5,-4.9,2.4,3,'dgreen')
    b.slab(-7.2,y,-1.6,14.4,2.6,'dorange',.6,n=3.6); [b.tile(-6.6+k*3.2,y+.6,.6,.24,3,.24,'dgreen') for k in range(5)]; b.slab(-7,y+3.6,-1.8,13.6,2.8,'dgreen',.25,n=3.4)
    for z in(3,6): b.tile(-7.6,y+.2,z,15.2,.18,.24,'steel',MET)
    for k in range(19): b.tile(-7.5+k*.8,y,2.4,.42,.2,4.4,'dbrown')
    y+=.38
    for x in(-1.2,.8,2.8): b.add(CYL,x,y,3.1,2,2,.3,'dred',4); b.add(CYL,x,y,6.1,2,2,.3,'dred',4)
    for x in(4.6,5.8): b.add(CYL,x,y,3.1,1.1,1.1,.3,'dred',4); b.add(CYL,x,y,6.1,1.1,1.1,.3,'dred',4)
    b.tile(-2,y+.9,3.5,8.6,.6,2.3,'black'); b.add(CYL,2.6,y+1.4,4.65,2.2,2.2,7.2,'black',5); [b.add(CYL,x,y+1.36,4.65,2.28,2.28,.2,'yellow',5,MET) for x in(.2,2.2,4.2)]; b.add(CYL,6.3,y+1.5,4.65,2,2,.3,'dgray',5)
    b.tile(-3.6,y+.9,3.2,2.8,1.4,2.9,'dgreen'); b.tile(-3.6,y+2.3,3.3,.3,1.8,2.7,'dgreen'); [b.tile(x,y+2.3,z,.3,1.8,.3,'dgreen') for x in(-3.6,-1.1) for z in(3.2,5.8)]; b.slab(-3.9,y+4.1,2.9,3.4,3.5,'dred',.3,n=1.7)
    b.cyl(5.2,y+3.4,4.65,.35,1,'black'); b.cone(5.2,y+4.4,4.65,.2,.1,'black') if False else None; b.cyl(5.2,y+4.4,4.65,.7,.9,'black'); b.cyl(3.4,y+3.5,4.65,.45,.7,'yellow',MET); b.cyl(1.6,y+3.5,4.65,.4,.6,'yellow',MET); b.ball(6.5,y+3.9,4.65,.36,'lamp',LAMP); b.tile(6.5,y,3.6,.9,.9,2.1,'red')
    b.tile(-7.4,y+.5,3.3,3.3,1.8,2.7,'dgreen'); [b.ball(-6.8+k*.8,y+2.5,4.2+(k%2)*.8,.5,'black') for k in range(4)]; [b.add(CYL,x,y,z,1.1,1.1,.3,'dred',4) for x in(-6.6,-5) for z in(3.1,6.1)]
@tpl('us_old_safety')
def _(b): # fire hall with a bell tower
    b.slab(-3.8,0,-3.8,7.6,7.6,'lgray',.2); y=.2; b.walls(-3.4,y,-3.4,6.8,6,6,['lbrick','dorange','lbrick'],{'f':[(1,2,0,3,'G'),(3.9,2,0,3,'G'),(1,1,4,5,'w'),(3,1,4,5,'w'),(5,1,4,5,'w')],'l':[(2,1,1,2,'w'),(2,1,4,5,'w')],'r':[(2,1,1,2,'w'),(2,1,4,5,'w')]},'white','red'); b.slab(-3.6,y+6*H,-3.6,7.2,6.4,'white',.4,n=3.6); b.parapet(-3.5,y+6*H+.4,-3.5,7,6.2,'lbrick')
    yy=y+6*H+.4; planks(b,-1.2,yy,-1.6,2.4,2.6,2.4,('white','cream')); [b.tile(x,yy+2.6,z,.3,1.9,.3,'white') for x in(-1.2,.9) for z in(-1.6,.5)]; b.cone(0,yy+3.1,-.4,.6,.9,'yellow',MET); b.slab(-1.5,yy+4.5,-1.9,3,3,'white',.25); b.cone(0,yy+4.75,-.4,1.7,2,'dred'); b.tile(-1.3,y+3.3*H,2.6,2.6,.7,.14,'cream')
@tpl('us_old_park')
def _(b): # bandstand
    b.slab(-4,0,-4,8,8,'green',.2,studs=True); b.cyl(0,.2,0,2.6,.7,'white'); 
    for k in range(8): a=k*math.pi/4+.39; b.cyl(2.25*math.cos(a),.9,2.25*math.sin(a),.14,2.7,'white'); 
    for k in range(8):
        if k!=2: a=k*math.pi/4; b.cyl(2.05*math.cos(a),.9,2.05*math.sin(a),.1,.8,'white')
    b.cyl(0,3.6,0,2.7,.3,'white'); b.cone(0,3.9,0,2.8,1.7,'red'); b.cyl(0,5.6,0,.3,.4,'white'); b.ball(0,6.2,0,.25,'yellow',MET); b.slab(-.8,.2,2.5,1.6,1.4,'stone',.2); [b.tree(x,z,.62,.2,c) for x,z,c in((-3.2,-3.2,'orange'),(3.2,-3.2,'green'),(3.2,3.1,'orange'))]
    for k in range(4): b.flower(-3.6+k*.4,3.5,('red','white','blue','white')[k],.2)
@tpl('us_old_water')
def _(b): # wooden tank on legs
    b.slab(-3,0,-3,6,6,'dtan',.2)
    for x in(-1.9,1.6):
        for z in(-1.9,1.6): b.tile(x,.2,z,.35,5.4,.35,'brown')
    for z in(-1.85,1.65): b.tile(-1.9,2.6,z,3.8,.2,.2,'dbrown'); b.tile(z,2.6,-1.9,.2,.2,3.8,'dbrown')
    b.slab(-2.3,5.6,-2.3,4.6,4.6,'dorange',.3); 
    for i in range(4): b.cyl(0,5.9+i*1.1,0,2.05,1.1,('dorange','brown')[i%2]); 
    [b.cyl(0,6.3+i*1.4,0,2.12,.16,'black') for i in range(3)]; b.cone(0,10.3,0,2.4,1.8,'dgray'); b.tile(1.9,4.6,-.2,1.6,.3,.4,'black'); b.cyl(3.3,3.6,0,.2,1.1,'black')
# ---- new ----
def lawn(b,c='green'): b.slab(-3.9,0,-3.9,7.8,7.8,c,.2,studs=True,n=3.9)
def mailbox(b,x,z): b.tile(x,.2,z,.14,.9,.14,'dbrown'); b.tile(x-.15,1.1,z-.25,.44,.4,.64,'white'); b.tile(x+.3,1.3,z,.06,.3,.2,'red')
@tpl('us_new_home1a')
def _(b): # ranch house with garage
    lawn(b); y=.2; planks(b,-3.7,y,-3.2,4.6,3.1,4.4,('sky','white','sky'),[('f',.5,.9,1.6,1.4,'w'),('f',2.9,0,1.1,2.3,'red'),('l',1.4,.9,1.4,1.3,'w'),('b',1.4,.9,1.6,1.3,'w')]); planks(b,.9,y,-3.2,2.9,2.9,5,('sky','white','sky')); b.gable(-4,y+3.1,-3.6,5.4,5.2,['dgray','sblue'],'white','x'); b.gable(.6,y+2.9,-3.6,3.3,5.8,['sblue','dgray'],'white','z')
    for k in range(4): b.tile(1.2,y+k*.58,1.82,2.3,.52,.14,'white')
    b.tile(1.2,.2,2,2.3,.06,1.9,'lgray'); b.tile(-.9,.2,1.4,1.1,.06,2.5,'lgray'); b.box(-2.8,y+4,-2.2,.9,2.6,.9,'lbrick'); mailbox(b,.4,3.4); b.bush(-3.3,1.7); b.bush(-2.4,1.8,'lime'); b.tree(-2.9,3,.55,.2,'orange')
@tpl('us_new_home1b')
def _(b): # two-storey colonial with a flag
    lawn(b); y=.2; planks(b,-3.6,y,-3.2,7.2,6.2,4.4,('cream','white','cream'),[('f',.6,.9,1.1,1.5,'w'),('f',5.4,.9,1.1,1.5,'w'),('f',.6,4,1.1,1.4,'w'),('f',3,4,1.1,1.4,'w'),('f',5.4,4,1.1,1.4,'w'),('f',3,0,1.2,2.4,'dred'),('l',1.4,.9,1.4,1.4,'w'),('r',1.4,4,1.4,1.4,'w')])
    for x in(-3.35,-1.55,1.45,3.25): b.tile(x,y+.85,1.3,.3,1.6,.1,'dblue'); b.tile(x,y+3.95,1.3,.3,1.5,.1,'dblue')
    b.gable(-3.9,y+6.2,-3.6,7.8,5.2,['dgray','dgray','sblue'],'cream','x'); b.box(2.4,y,-3.7,1.1,10.4,.9,'lbrick'); porch(b,-3.4,0,1.3,6.8,1.6,3.3,'white','dgray',5,False); usflag(b,-3.4,3.3,4.6); mailbox(b,3.3,3.5); b.tree(2.2,3.2,.5,.2)
def walkup(b,c,n,trim='stone',escape=True):
    b.slab(-3.9,0,-3.8,7.8,7.6,'lgray',.25); y=.25; b.walls(-3.6,y,-3.5,7.2,6.4,3,'stone' if trim=='stone' else 'dgray',{'f':[(.8,1.8,0,2,'g'),(3.1,1,0,2,'d'),(4.6,1.8,0,2,'g')]},'black','dgreen'); y+=3*H
    for k in range(n):
        b.slab(-3.75,y,-3.65,7.5,6.7,trim,.22,n=3.75); y+=.22; w=[(1,1,0,2,'w'),(3.1,1,0,2,'w'),(5.2,1,0,2,'w')]; b.walls(-3.6,y,-3.5,7.2,6.4,2,c,{'f':w,'b':w,'l':[(1.5,1,0,2,'w'),(4,1,0,2,'w')],'r':[(1.5,1,0,2,'w'),(4,1,0,2,'w')]},'cream')
        if escape:
            b.tile(-1.9,y+.1,2.95,3.8,.1,.85,'black'); b.tile(-1.9,y+.75,3.72,3.8,.08,.08,'black'); [b.tile(-1.9+q*.62,y+.1,3.72,.07,.7,.07,'black') for q in range(7)]
            for q in range(5): b.tile(-1.5+q*.5 if k%2 else 1.1-q*.5,y+.2+q*.42,3.1,.5,.08,.5,'black')
        y+=2*H
    b.slab(-3.9,y,-3.8,7.8,7.1,trim,.5,n=3.9); [b.tile(-3.7+q*.9,y-.35,2.95,.35,.35,.35,trim) for q in range(9)]; b.parapet(-3.7,y+.5,-3.6,7.4,6.6,c[0]); y+=.5
    for x in(1,2.6):
        for z in(-2.4,-.9): b.tile(x,y,z,.2,1.4,.2,'dgray')
    for i in range(2): b.cyl(1.9,y+1.4+i*1.1,-1.55,1.15,1.1,('dorange','brown')[i])
    b.cone(1.9,y+3.6,-1.55,1.3,.9,'dgray'); b.box(-2.6,y,-2.4,1.6,1.2,1.6,'lgray')
tpl('us_new_home2a')(lambda b:walkup(b,['lbrick','lbrick','dorange'],3))
@tpl('us_new_home2b')
def _(b): # brownstone pair with stoops
    b.slab(-3.9,0,-3.8,7.8,7.6,'lgray',.25)
    for x0,c in((-3.8,['brown','dorange','brown']),(0,['dred','dred','brown'])):
        w=[(.6,1,c0,c0+2,'w') for c0 in(3,6,9)]+[(2.2,1,c0,c0+2,'w') for c0 in(3,6,9)]; b.walls(x0,.25,-3.5,3.8,5.6,11,c,{'f':w+[(.6,1,0,1,'w')],'b':w},'stone'); b.tile(x0+2.1,1.6,1.95,1.2,2.6,.3,'dgreen')
        for i in range(4): b.tile(x0+2,.25,2+i*.45,1.4,1.35-i*.32,.5,'brown')
        for yy in(3.4,7,10.6): b.tile(x0+.05,yy,2.1,3.7,.22,.2,'stone')
        b.tile(x0-.05,.25+11*H,-3.6,3.9,.6,6.1,'stone'); b.tile(x0+.1,.85+11*H,1.9,3.6,.4,.5,c[0]); b.box(x0+.6,.85+11*H,-2.4,1,1.8,1,'lbrick')
    b.tree(-3.2,3.3,.45,.2); b.tile(-.3,.25,3.2,.12,1,.12,'black'); b.lamp(.2,3.6)
@tpl('us_new_home3a')
def _(b): # art deco apartments
    b.slab(-4,0,-4,8,8,'lgray',.25); y=.25; b.walls(-3.8,y,-3.8,7.6,7,3,'stone',{'f':[(.8,2,0,2,'g'),(3.3,1,0,2,'d'),(4.8,2,0,2,'g')]},'black','yellow'); y+=3*H
    def block(x0,z0,w,d,y,n,c):
        for k in range(n):
            b.tile(x0,y,z0,w,2.3,d,c)
            m=int(w/1.45); 
            for i in range(m):
                x=x0+(i+.5)*w/m-.4
                for z in(z0+d-.04,z0-.08): b.tile(x,y+.35,z,.8,1.55,.12,'glass',WIN); b.tile(x-.04,y,z,.88,.3,.12,'yellow' if k==n-1 else 'dtan')
            for i in range(int(d/1.5)):
                z=z0+(i+.5)*d/int(d/1.5)-.4
                for x in(x0-.08,x0+w-.04): b.tile(x,y+.35,z,.12,1.55,.8,'glass',WIN)
            for i in range(m+1): b.tile(x0+i*w/m-.13,y,z0+d-.02,.26,2.3,.2,'cream')
            y+=2.3
        b.tile(x0-.1,y,z0-.1,w+.2,.35,d+.2,'cream'); return y+.35
    b.slab(-3.9,y,-3.9,7.8,7.2,'cream',.35,n=3.9); y=block(-3.6,-3.6,7.2,6.6,y+.35,5,'tan'); y=block(-2.8,-2.9,5.6,5.2,y,3,'tan'); y=block(-1.9,-2.1,3.8,3.6,y,2,'tan'); b.tile(-1,y,-1.2,2,1.4,1.8,'cream'); b.cyl(0,y+1.4,-.3,.14,3,'yellow',MET); b.ball(0,y+4.5,-.3,.2,'red',LAMP); b.tile(-1.6,2.9,2.9,3.2,.25,1,'yellow'); b.tree(-3.4,3.6,.4); b.tree(3.4,3.6,.4)
@tpl('us_new_home3b')
def _(b): # glass condominium with balconies
    b.slab(-4,0,-4,8,8,'dgray',.25); y=tower(b,-3.4,-3.4,6.8,6.4,.25,1,'dgray')
    for k in range(10):
        s=1 if k%4<2 else -1; b.slab(-3.7,y,-3.7,7.4,7.1,'white',.28,n=3.7); y+=.28; b.tile(-3.3,y,-3.3,6.6,2.2,6.2,'dblue'); [b.tile(-3.3+q*1.65+.05,y,2.86,1.55,2.2,.14,'glass',WIN) for q in range(4)]; [b.tile(-3.3+q*1.65+.05,y,-3.4,1.55,2.2,.14,'glass',WIN) for q in range(4)]; [b.tile(x,y,-3.2+q*1.5,.14,2.2,1.4,'sky',WIN) for q in range(4) for x in(-3.4,3.27)]
        x=.2 if s>0 else -3.6; b.tile(x,y-.28,3.3,3.4,.28,.7,'white'); b.tile(x,y,3.86,3.4,.8,.1,'sky',WAT); y+=2.2
    b.slab(-3.7,y,-3.7,7.4,7.1,'white',.35,n=3.7); b.tile(-2.6,y+.35,-2.4,3,1.5,2.4,'lgray'); b.slab(.9,y+.35,-1.8,2.2,3.4,'azure',.2); b.bush(-2.4,1.6,'green',y+.35); b.tree(-3.5,3.7,.4) if False else None
@tpl('us_new_shop')
def _(b): # corner store with petrol pumps
    b.slab(-4,0,-4,8,8,'dgray',.2); y=.2; b.walls(-3.9,y,-3.9,7.8,3.6,3,['white','cream'],{'f':[(1,2,0,2,'g'),(3.4,1,0,2,'d'),(5,2,0,2,'g')]},'red','azure'); b.slab(-4,y+3*H,-4,8,3.9,'red',.7,n=4); b.tile(-2.4,y+3*H+.1,-.12,4.8,.5,.12,'white'); b.tile(-3.9,y+3*H-.45,-.3,7.8,.3,.8,'yellow')
    for x in(-2.6,2.2): b.tile(x,y,1.9,.45,4,.45,'white')
    b.slab(-3.9,y+4,.4,7.8,3.5,'white',.75,n=3.9); b.tile(-3.92,y+4.2,.38,7.84,.3,3.54,'red')
    for x in(-2.65,2.1): b.slab(x-.5,y,1.3,1.6,1.8,'lgray',.2); b.tile(x-.35,y+.2,1.6,.7,1.5,1.1,'red'); b.tile(x-.36,y+1.1,1.9,.72,.45,.5,'glass',WAT)
    b.tile(3.5,y,3.4,.25,6.4,.25,'steel',MET); b.tile(2.7,y+5,3.35,1.3,1.6,.35,'yellow'); b.tile(2.8,y+5.2,3.3,1.1,.35,.45,'red'); b.tile(2.8,y+5.9,3.3,1.1,.35,.45,'red'); b.tile(-.7,y,.6,1.4,.7,.6,'blue')
@tpl('us_new_work',2)
def _(b): # brick factory with saw-tooth roof and tank
    b.slab(-7.6,0,-7.6,15.2,15.2,'dgray',.2,n=3.8); y=.2
    b.walls(-7.2,y,-7.2,14.4,8.4,5,['lbrick','dorange','lbrick'],{'f':[(1,3,2,4,'w'),(5,3,0,3,'G'),(9,3,0,3,'G'),(12.6,1,0,2,'d')],'b':[(1,3,2,4,'w'),(5,3,2,4,'w'),(9,3,2,4,'w')],'l':[(1,2,2,4,'w'),(5,2,2,4,'w')],'r':[(1,2,2,4,'w'),(5,2,2,4,'w')]},'cream','dgreen'); y+=5*H; b.slab(-7.4,y,-7.4,14.8,8.8,'stone',.4,n=3.7)
    for k in range(4): b.add(SLOPE,-5.5+k*3.6,y+.4,-3.1,3.5,2.2,8,'sblue',3); b.tile(-3.85+k*3.6,y+.6,-6.9,.14,1.8,7.6,'glass',WIN)
    for i in range(10): b.cyl(5.9,.2+i*1.5,3.2,.95-.035*i,1.5,'lbrick' if i<8 else 'dgray')
    for x in(-6.6,-4.4):
        for z in(3.4,5.6): b.tile(x,.2,z,.25,6.4,.25,'steel',MET)
    for i in range(3): b.cyl(-5.4,6.6+i*1.1,4.6,1.7,1.1,'red' if i==1 else 'white')
    b.cone(-5.4,9.9,4.6,1.8,1.3,'dgray'); b.cyl(-5.4,.2,4.6,.25,6.4,'lgray')
    b.box(-2,.2,3,1.9,1.7,3.6,'white'); b.box(-2,.2,1.6,1.9,1.4,1.2,'red'); [b.add(CYL,x,.2,z,.7,.7,.3,'black',5) for x in(-2,-.1) for z in(2,3.8,6)]; b.box(1.4,.2,3,1.9,1.7,3.6,'yellow'); b.box(1.4,.2,1.6,1.9,1.4,1.2,'blue')
@tpl('us_new_workb',2)
def _(b): # logistics centre
    b.slab(-7.6,0,-7.6,15.2,15.2,'dgray',.2,n=3.8); y=.2
    for k in range(6): b.slab(-7.3,y+k*H,-7.3,14.6,8.6,('white','white','lgray','white','azure','white')[k],H,n=3.65)
    y+=6*H; b.slab(-7.4,y,-7.4,14.8,8.8,'lgray',.4,n=3.7); [b.box(-6+k*3.4,y+.4,-5.6+(k%2)*3,1.6,1,1.6,'lgray') for k in range(4)]; [b.cyl(-5.2+k*3.4,y+1.4,-4.8+(k%2)*3,.55,.2,'dgray') for k in range(4)]
    b.tile(-6.8,y-2.1,1.3,5,1.3,.16,'orange'); 
    for k in range(5): x=-6.8+k*2.8; b.tile(x,.9,1.3,2,2.6,.16,'dgray'); [b.tile(x+.1,1+q*.6,1.44,1.8,.5,.06,'lgray') for q in range(4)]; b.tile(x-.15,.2,1.3,.2,3.6,.5,'yellow')
    for x,c in((-6.7,'red'),(-1.1,'blue'),(4.5,'white')): # trailers
        b.box(x,.75,1.9,1.9,2,3.8,'white' if c!='white' else 'orange'); b.box(x+.1,.5,5.8,1.7,1.6,1.2,c); b.tile(x+.15,1.3,6.98,1.6,.7,.1,'glass',WIN); [b.add(CYL,q,.2,z,.7,.7,.3,'black',5) for q in(x+.1,x+1.8) for z in(2.5,3.4,6.4)]
    for x in(-3.6,2.2): b.tile(x,.2,2,.12,.03,5,'white')
@tpl('us_new_tavern')
def _(b): # chrome diner
    b.slab(-4,0,-4,8,8,'lgray',.2); y=.2; b.tile(-3.8,y,-3.4,7.6,.9,4.6,'steel',MET); b.tile(-3.75,y+.9,-3.35,7.5,1.5,4.5,'glass',WIN); b.tile(-3.85,y+2.4,-3.45,7.7,.35,4.7,'red'); b.tile(-3.8,y+2.75,-3.4,7.6,.6,4.6,'steel',MET); b.tile(-3.5,y+3.35,-3.1,7,.35,4,'white')
    for x in(-3.8,-2.3,-.85,.65,2.1,3.55): b.tile(x,y+.9,1.1,.25,1.5,.14,'steel',MET)
    for z in(-3.4,-1.2,1): b.tile(-3.84,y+.9,z,7.68,1.5,.2,'steel',MET)
    b.tile(-.75,y,1.1,1.5,2.4,.35,'red'); b.tile(-.5,y+.3,1.42,1,1.9,.08,'glass',WIN); b.tile(-3.82,y+.35,1.18,7.64,.18,.06,'red'); b.slab(-1,.2,1.5,2,2.4,'white',.1)
    for x in(-2.8,2.7): b.tile(x-.12,y,2.9,.24,6.6 if x>0 else .1,.24,'steel',MET)
    b.tile(1.5,y+4.6,2.8,2.4,1.9,.4,'red'); b.tile(1.7,y+5.4,2.72,2,.8,.56,'white'); b.tile(1.9,y+4.8,2.72,1.6,.4,.56,'yellow',LAMP); b.add(SLOPE,3.1,y+6.5,3,1.4,1.1,.4,'yellow',1); b.tile(-3.4,y,2.6,1.6,.5,1.1,'azure'); b.tile(-3.1,y+.5,2.7,.9,.35,.9,'black'); b.bush(-1.6,3.5)
@tpl('us_new_school',2)
def _(b): # high school with a yellow bus
    b.slab(-7.6,0,-7.6,15.2,15.2,'lgray',.2,n=3.8); y=.2; w=[(1,3,1,2,'w'),(10.4,3,1,2,'w'),(1,3,4,5,'w'),(10.4,3,4,5,'w')]
    b.walls(-7.2,y,-7,14.4,6.8,6,['lbrick','lbrick','dorange'],{'f':w,'b':w,'l':[(2,2,1,2,'w'),(2,2,4,5,'w')],'r':[(2,2,1,2,'w'),(2,2,4,5,'w')]},'white'); b.slab(-7.4,y+6*H,-7.2,14.8,7.2,'white',.5,n=3.7); b.walls(-2.2,y,-.6,4.4,2.4,7,'stone',{'f':[(1,2.4,0,2,'g'),(1,2.4,3,6,'g')]},'white'); b.slab(-2.4,y+7*H,-.8,4.8,2.8,'white',.4); b.add(CYL,0,y+7*H-1.7,1.8,1.3,1.3,.14,'white',4)
    b.tile(-7,.2,2.6,9,.05,4.6,'black'); [b.tile(-6.6+k*1.7,.24,2.8,.1,.03,1.6,'white') for k in range(5)]; b.box(-6.2,.55,4.9,4.6,1.7,1.7,'yellow'); b.box(-1.6,.55,5,.9,1,1.5,'yellow'); [b.add(CYL,x,.2,z,.8,.8,.3,'black',4) for x in(-5.3,-1.4) for z in(4.9,6.6)]; [b.tile(-6+k*1.1,1.4,6.56,.8,.6,.08,'glass',WIN) for k in range(4)]; b.tile(-6.2,1.1,6.57,4.6,.1,.07,'black')
    usflag(b,3.2,3.2,8); b.slab(2.8,.2,4.6,4.4,2.6,'green',.12,studs=True,n=2.2); b.tree(5.4,3.4,.9,.2,'orange'); b.tree(6.4,5.8,.8,.3); b.tree(3.8,5.9,.7,.3,'orange')
@tpl('us_new_landmark',2)
def _(b): # art deco skyscraper
    b.slab(-7.6,0,-7.6,15.2,15.2,'lgray',.3,n=3.8); y=.3
    def block(w,d,h,y,c='tan',cr='stone'):
        x0,z0=-w/2,-d/2; b.tile(x0+.12,y,z0+.12,w-.24,h,d-.24,'dgray')
        m=round(w/1.1); 
        for i in range(m+1): [b.tile(max(x0,min(x0+w-.48,x0+i*w/m-.24)),y,z,.48,h,.3,cr if i in(0,m) else c) for z in(z0-.06,z0+d-.24)]
        n=round(d/1.1)
        for i in range(1,n): [b.tile(x,y,z0+i*d/n-.24,.3,h,.48,c) for x in(x0-.06,x0+w-.24)]
        r=int(h/1.5)
        for i in range(m):
            for k in range(r):
                for z in(z0+.02,z0+d-.12): b.tile(x0+(i+.5)*w/m-.3,y+k*h/r+.4,z,.6,.95,.1,'glass',WIN)
        for i in range(n):
            for k in range(r):
                for x in(x0+.02,x0+w-.12): b.tile(x,y+k*h/r+.4,z0+(i+.5)*d/n-.3,.1,.95,.6,'glass',WIN)
        b.tile(x0-.1,y+h,z0-.1,w+.2,.4,d+.2,cr); return y+h+.4
    b.tile(-7,y,-7,14,4.6,13.4,'stone'); [b.tile(-6.4+k*2.2,y+.5,6.34,1.6,3.2,.14,'glass',WIN) for k in range(6)]; b.tile(-1.6,y,6.3,3.2,4,.5,'yellow',MET); b.tile(-1.2,y,6.75,2.4,3.2,.12,'black'); b.slab(-7.2,y+4.6,-7.2,14.4,13.8,'cream',.5,n=3.6)
    y=block(11,10.5,9,y+5.1); y=block(8.6,8.4,12,y); y=block(6.6,6.4,13,y); y=block(4.8,4.6,6,y); y=block(3.4,3.2,3.4,y)
    b.cyl(0,y,0,1.2,1.4,'steel',MET); b.cyl(0,y+1.4,0,.8,1.6,'glass',WIN); b.cone(0,y+3,0,.85,2,'steel',MET); b.cyl(0,y+5,0,.12,5,'steel',MET); b.ball(0,y+10.1,0,.22,'red',LAMP); usflag(b,-6.4,7,4.6,.3); usflag(b,4.6,7,4.6,.3)
@tpl('us_new_park')
def _(b): # basketball court and picnic table
    b.slab(-4,0,-4,8,8,'green',.2,studs=True); b.tile(-3.6,.2,-3.6,7.2,.24,4.8,'dred'); 
    for x,z,w,d in((-3.4,-3.4,6.8,.1),(-3.4,.9,6.8,.1),(-3.4,-3.4,.1,4.4),(3.3,-3.4,.1,4.4),(-.05,-3.4,.1,4.4)): b.tile(x,.44,z,w,.03,d,'white')
    b.cyl(0,.44,-1.2,.8,.03,'white'); b.cyl(0,.45,-1.2,.68,.035,'dred')
    for s in(-1,1): b.tile(s*3.4-.1,.4,-1.3,.2,3.1,.2,'dgray'); b.tile(s*3.1-.06,2.9,-2,.12,1.1,1.6,'white'); b.cyl(s*2.75,3,-1.2,.32,.08,'orange')
    b.tile(-2.6,.75,2.2,2.2,.14,.9,'dorange'); b.tile(-2.6,.5,1.6,2.2,.12,.4,'dorange'); b.tile(-2.6,.5,3.3,2.2,.12,.4,'dorange'); [b.tile(x,.2,1.7,.16,.6,1.9,'brown') for x in(-2.3,-.9)]; b.tree(2.8,2.9,.75,.2,'orange'); b.tree(1.2,3.3,.5,.2); b.ball(1.6,.65,-.4,.22,'orange')
X.people(tpl,'us','cowboy','cap'); X.dirt_roads('us_old'); X.recolor_roads('us_new','new',{},'yellow')
tpl('us_old_cart')(X.wagon); tpl('us_new_van')(X.pickup); tpl('us_new_bus')(X.schoolbus)
def maple(b): b.tree(0,0,1,0,'orange')
for e in('old','new'): tpl(f'us_{e}_tree_lime')(maple)

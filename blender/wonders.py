"""Buildings that a city earns by rising in rank."""
import math
from kit import *
from town import tpl, timber

def flag(b,x,y,z,h,c,dx=1.2): b.cyl(x,y,z,.09,h,'black'); b.tile(min(x,x+dx),y+h-.8,z-.04,abs(dx),.75,.08,c); b.ball(x,y+h+.12,z,.13,'yellow',MET)

@tpl('old_tavern')
def _(b):
    b.slab(-3.5,0,-3.5,7,7,'dtan',.2); y=.2
    b.walls(-3,y,-3,6,5,3,['tan','dtan','tan'],{'f':[(1,1,0,2,'d'),(3,2,1,2,'w')],'l':[(1,2,1,2,'w')],'r':[(1,2,1,2,'w')],'b':[(2,2,1,2,'w')]},'dbrown','dred'); y+=3*H
    b.slab(-3.5,y,-3.5,7,6,'dbrown'); y+=P
    timber(b,-3.5,y,-3.5,7,6,'cream'); y+=3*H
    b.gable(-4,y,-4,8,7,['green','dgreen','green'],'cream','x')
    b.box(1.5,y+1.2,-2.5,1,4.4,1,'dorange'); b.tile(1.4,y+5.6,-2.6,1.2,.25,1.2,'dgray')
    b.tile(3.0,3.7,2.1,.2,.2,1.5,'black'); b.tile(3.05,2.3,2.4,.1,1.3,1.1,'yellow'); b.tile(3.0,2.5,2.6,.2,.8,.6,'dorange')      # hanging sign with a mug
    b.cyl(-2.6,.2,3,.45,1.1,'dorange'); b.cyl(-2.6,.5,3,.49,.12,'black'); b.cyl(-1.6,.2,3.2,.4,.9,'brown')
    b.cyl(1.1,.2,3,.18,.8,'dbrown'); b.cyl(1.1,1,3,.75,.15,'brown'); b.cyl(1.35,1.15,3.1,.16,.32,'yellow'); b.cyl(.85,1.15,2.9,.16,.32,'yellow'); b.cyl(2.2,.2,3.1,.28,.55,'dorange'); b.lamp(-3.6,3.6)
@tpl('new_tavern')
def _(b):
    b.slab(-4,0,-4,8,8,'tan',.2); y=.2
    b.walls(-3.5,y,-3.5,7,5,3,['white','cream','white'],{'f':[(1,3,0,2,'g'),(5,1,0,2,'d')],'l':[(1,3,1,2,'g')],'r':[(1,3,1,2,'g')],'b':[(2,3,1,2,'w')]},'dgreen','dgreen'); y+=3*H
    b.slab(-3.5,y,-3.5,7,5,'dgreen',.3); y+=.3; b.parapet(-3.5,y,-3.5,7,5,'dgreen')
    for k in range(7): b.add(SLOPE,-3+k,2.5,2.1,1,.8,1.3,'dgreen' if k%2 else 'white',0)
    b.cyl(0,y,-1,1.5,.3,'white'); b.cyl(0,y+.3,-1,.7,.3,'white'); b.cyl(0,y+.6,-1,1.15,1.5,'white'); b.cyl(0,y+2.05,-1,.98,.1,'brown'); b.tile(1.1,y+.95,-1.15,.75,.25,.3,'white'); b.tile(1.6,y+.95,-1.15,.25,.9,.3,'white'); b.tile(1.1,y+1.6,-1.15,.75,.25,.3,'white')
    for x,c in((-2.5,'red'),(.6,'yellow')): b.cyl(x,.2,3.1,.1,2.7,'white'); b.cone(x,2.7,3.1,1.25,.7,c); b.cyl(x,1,3.1,.6,.12,'white'); b.cyl(x-.8,.2,3.4,.24,.55,'dgray'); b.cyl(x+.8,.2,2.9,.24,.55,'dgray')
    b.bush(3.2,3.3); b.bush(3.2,2.4,'lime')
@tpl('old_arena',2)
def _(b): # jousting field
    b.slab(-7.5,0,-7.5,15,15,'tan',.2,n=5)
    b.fence(-5,.6,10,'x','red'); b.fence(-7.2,7.2,5,'x','white'); b.fence(2.2,7.2,5,'x','white')
    for r in range(3): b.slab(-6,.2+r*.0,-5-r*.9+1.2,12,.9,('dorange','brown','dorange')[r],.7+r*.75,n=4)
    for i in range(11):
        for r in range(3):
            if (i*3+r*5)%7<4: b.cyl(-5+i,.9+r*.75,-4.25-r*.9+.9,.28,.55,('red','blue','yellow','green','white')[(i+r*2)%5]); b.ball(-5+i,1.65+r*.75,-4.25-r*.9+.9,.22,'nougat')
    for x in(-6.2,-2.2,1.9,5.9): b.tile(x,.2,-6.7,.3,5.6,.3,'dbrown'); b.tile(x,.2,-3.4,.3,4.6,.3,'dbrown')
    for k in range(13): b.add(SLOPE,-6+k,4.75,-4.9,1,1.3,4,'red' if k%2 else 'white',0)
    for x,c in((-6.8,'blue'),(6.8,'red')):
        b.cyl(x*.86,.2,4.6,1.3,2,'white'); b.cone(x*.86,2.2,4.6,1.55,2,c); flag(b,x*.86,4.0,4.6,1.7,c,1.1 if x<0 else -1.1); flag(b,x,.2,1,5,c,1.4 if x<0 else -1.4)
    for x,z,c,s in((-3.2,1.6,'white',1),(3.2,-.5,'dbrown',-1)): # knights on horseback
        b.tile(x-.9,.9,z-.3,1.8,.8,.6,c); 
        for dx in(-.75,.5):
            for dz in(-.28,.08): b.tile(x+dx,.2,z+dz,.24,.8,.2,c)
        b.tile(x+s*.95-.25,1.4,z-.2,.5,.9,.4,c); b.tile(x+s*1.3-.3,2.0,z-.18,.6,.38,.36,c); b.tile(x-.6,1.6,z-.36,1.2,.22,.72,'blue' if s>0 else 'red'); b.tile(x-.3,1.8,z-.3,.55,.85,.6,'steel',MET); b.cyl(x-.02,2.65,z,.27,.5,'steel',MET); b.tile(x-.6 if s>0 else x-2.6,2.0,z+.32,3.2,.12,.12,'yellow')
    b.tree(-6.6,-6.6,.8); b.tree(6.7,-6.7,.8,0,'lime')
@tpl('new_arena',2)
def _(b): # stadium
    b.slab(-7.5,0,-7.5,15,15,'lgray',.2,n=5); b.slab(-4,.2,-2.5,8,5,'green',.15,n=2)
    for i in range(4): b.tile(-4+i*2,.35,-2.5,1,.03,5,'lime')
    b.tile(-.05,.38,-2.5,.1,.03,5,'white'); b.cyl(0,.36,0,.9,.03,'white'); b.cyl(0,.37,0,.78,.035,'green')
    for z in(-2.5,2.4): b.tile(-4,.38,z,8,.03,.1,'white')
    for x in(-4,3.9): b.tile(x,.38,-2.5,.1,.03,5,'white'); b.tile(x,.35,-.7,.1,.8,.1,'white'); b.tile(x,.35,.6,.1,.8,.1,'white'); b.tile(x,1.1,-.7,.1,.1,1.4,'white')
    seat=('blue','azure','white','red')
    for r in range(4):
        h=.6+r*.8; a=4.6+r*.65; c=3.1+r*.75
        for s in(-1,1):
            z0=s*c-(.75 if s<0 else 0); x=-a-.65
            while x<a+.65-1e-6: l=min(2,a+.65-x); b.tile(x,.2,z0,l,h,.75,seat[(r+int((x+20)/2))%2] if (r+int(x))%5 else seat[2+(r%2)]); x+=l
            x0=s*a-(.65 if s<0 else 0); z=-c
            while z<c-1e-6: l=min(2,c-z); b.tile(x0,.2,z,.65,h,l,seat[(r+int((z+20)/2))%2] if (r+int(z))%4 else seat[2]); z+=l
    b.slab(-7.4,.2,-6.7,14.8,.6,'white',4.4,n=3.7); b.slab(-7.4,.2,6.1,14.8,.6,'white',2.9,n=3.7); b.slab(-7.4,3.1,6.1,14.8,.6,'blue',.3,n=3.7); b.tile(-3,1,6.7,6,1.3,.12,'blue')
    for s in(-1,1): b.slab(-7.4 if s<0 else 6.8,.2,-6.1,.6,12.2,'white',2.9,n=3.05)
    b.slab(-7.4,4.6,-6.9,14.8,2.8,'lgray',.25,n=3.7)
    for x in(-7,7):
        for z in(-7,7):
            b.cyl(x,.2,z,.2,9.6,'steel',MET); b.tile(x-.8,9.5,z-.15,1.6,1.4,.3,'dgray')
            for i in range(3):
                for j in range(2): b.tile(x-.68+i*.48,9.62+j*.62,z-.27 if z>0 else z+.15,.38,.48,.12,'lamp',LAMP)
@tpl('old_wonder',2)
def _(b): # castle
    b.slab(-7.5,0,-7.5,15,15,'green',.2,studs=True,n=5); y=.2; st=['lgray','lgray','dgray','lgray']
    b.walls(-6,y,-6,12,12,5,st,{'f':[(4.5,3,0,3,'d')]},'dbrown','brown')
    for i in range(12):
        if i%2==0:
            for z in(-6,5): b.box(-6+i,y+5*H,z,1,.8,1,'lgray')
            if 0<i<11:
                for x in(-6,5): b.box(x,y+5*H,-6+i,1,.8,1,'lgray')
    for x in(-6,6):
        for z in(-6,6):
            for i in range(8): b.cyl(x,y+i*H,z,1.45,H,st[i%4])
            b.cyl(x,y+8*H,z,1.7,.5,'dgray'); b.cone(x,y+8*H+.5,z,1.75,3.6,'dblue' if x*z>0 else 'dred'); flag(b,x,y+8*H+3.9,z,1.5,'yellow',.9 if x>0 else -.9)
            for s in(4,): b.tile(x-.18,y+s*H,z+(1.36 if z>0 else -1.46),.36,1.2,.1,'black')
    for x in(-3,2): 
        b.walls(x-.5,y,5,2,2,7,st); b.cone(x+.5,y+7*H,6,1.15,2.2,'dred')
    b.slab(-1.5,.2,6.9,3,.6,'brown',.12,n=1); b.tile(-1.4,y+3.6*H,6.05,2.8,1.4,.12,'red'); b.cone(0,y+3.8*H,6.25,.3,.6,'yellow')
    b.walls(-3,y,-4.5,6,6,9,['tan','lgray','tan'],{'f':[(2.5,1,0,2,'d'),(1,1,4,6,'w'),(4,1,4,6,'w'),(2,2,6,8,'w')],'l':[(2,2,5,7,'w')],'r':[(2,2,5,7,'w')],'b':[(2,2,5,7,'w')]},'white','dbrown')
    yy=y+9*H; b.slab(-3.25,yy,-4.75,6.5,6.5,'dgray',P,n=3.25)
    for i in range(6):
        if i%2==0:
            for z in(-4.5,.5): b.box(-3+i,yy+P,z,1,.8,1,'lgray')
    b.cyl(0,yy+P,-1.5,1.9,2.4,'tan'); b.cone(0,yy+P+2.4,-1.5,2.2,4.4,'dblue'); flag(b,0,yy+P+6.7,-1.5,2,'red')
    b.tree(-4,3,.7,.2); b.tree(4,3,.7,.2,'lime')
@tpl('new_wonder',2)
def _(b): # rocket launch pad
    b.slab(-7.5,0,-7.5,15,15,'lgray',.25,n=5); b.cyl(0,.25,0,4.6,.35,'dgray')
    for k in range(12):
        a=k*math.pi/6; b.tile(5.6*math.cos(a)-.4,.25,5.6*math.sin(a)-.4,.8,.06,.8,'yellow' if k%2 else 'black')
    for k in range(4):
        a=k*math.pi/2+.785; b.box(1.9*math.cos(a)-.4,.6,1.9*math.sin(a)-.4,.8,1.3,.8,'dgray')
    y=1.9
    for x,z in((0,0),(.95,0),(-.95,0),(0,.95),(0,-.95)): b.add(CONE,x,y-.7,z,.8,.9,.8,'black',0)
    for i in range(12): b.cyl(0,y+.2+i*H,0,1.75,H,'orange' if i<8 else 'white')
    b.cyl(0,y+.2+4*H,0,1.8,.35,'black'); b.cyl(0,y+.2+8*H,0,1.8,.35,'black'); top=y+.2+12*H
    b.cone(0,top,0,1.75,1.8,'white'); b.cyl(0,top+1.7,0,.85,1.4,'lgray'); b.cone(0,top+3.1,0,.85,1.5,'red'); b.cyl(0,top+4.4,0,.07,1.4,'black')
    for s in(-1,1):
        for i in range(9): b.cyl(0,y+i*H,s*2.55,.78,H,'white' if i!=4 else 'red')
        b.cone(0,y+9*H,s*2.55,.78,1.9,'red'); b.add(CONE,0,y-.8,s*2.55,1.1,.9,1.1,'black',0)
    for i in range(13): # service tower
        yy=.25+i*1.6
        for x in(-5.6,-3.9):
            for z in(-.95,.65): b.tile(x,yy,z,.3,1.6,.3,'red')
        b.tile(-5.6,yy+1.4,-.95,2,.18,1.9,'dred')
    b.tile(-5.1,.25,-.5,1,21,1,'steel',MET); b.tile(-3.9,17.4,-.35,2.3,.5,.7,'red'); b.tile(-3.9,10.4,-.35,2.3,.5,.7,'red'); b.cyl(-4.6,21.2,0,.1,3.4,'red'); b.ball(-4.6,24.8,0,.24,'red',LAMP)
    b.walls(2.8,.25,4.2,4,2.8,2,'white',{'f':[(.4,3,0,2,'g')]},'azure','azure'); b.slab(2.6,.25+2*H,4,4.4,3.2,'azure',.3,n=2.2); b.cyl(6.2,2.95,5,.1,1,'black'); b.add(CONE,6.2,3.8,5,1.5,.5,1.5,'white')
    b.ball(5.6,1.75,-5,1.4,'white'); b.ball(-5.6,1.45,-5.4,1.15,'white'); b.tile(3.4,.25,-5.2,1.2,.3,.4,'dgray'); flag(b,6.8,.25,2.4,4.5,'blue',-1.4)

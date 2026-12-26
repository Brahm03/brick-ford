import math
from kit import *
T={}
def tpl(name,size=1):
    def deco(f): b=Build(name,size); f(b); T[name]=b; return f
    return deco

# ---------------- OLD ERA ----------------
def cottage(b,wall,roof,door,flip):
    b.slab(-3,0,-3,6,6,'dgray')
    op={'f':[(1 if not flip else 4,1,0,2,'d'),(3 if not flip else 1,2,0+1,2,'w')],'b':[(2,2,1,2,'w')],'l':[(2,2,1,2,'w')],'r':[(2,2,1,2,'w')]}
    b.walls(-3,P,-3,6,6,3,wall,op,'dbrown',door,'dbrown' if flip else None)
    b.gable(-3.5,P+3*H,-4,7,8,roof,wall,'x')
    b.box(1,P+3*H+2.4,-2,1,3.6,1,'dgray'); b.tile(.9,P+3*H+6,-2.1,1.2,.25,1.2,'lgray')
    b.bush(-3.4,3.5); b.bush(3.4,3.4,'lime'); b.flower(2.3,3.6,'red'); b.flower(1.7,3.5,'yellow'); b.tile(-2.2 if not flip else .8,0,3,1.4,.12,1,'lgray')
tpl('old_home1a')(lambda b:cottage(b,['cream','cream','white'],['straw','straw','dtan'],'brown',0))
tpl('old_home1b')(lambda b:cottage(b,['tan','dtan','tan'],['dorange','brown','dorange'],'dgreen',1))
def timber(b,x0,y,z0,w,d,wall='white'):
    """Half-timbered storey, 3 courses."""
    b.walls(x0,y,z0,w,d,3,wall,{'f':[(1,1,1,2,'w'),(w-2,1,1,2,'w'),(w/2-1,2,1,2,'w')],'b':[(1,1,1,2,'w'),(w-2,1,1,2,'w')],'l':[(d/2-1,2,1,2,'w')],'r':[(d/2-1,2,1,2,'w')]},'dbrown')
    e=.14
    for zz in(z0-e,z0+d):
        for yy in(y,y+3*H-.3): b.tile(x0-e,yy,zz,w+2*e,.3,e,'dbrown')
        for k in(0,w/2-1.35,w/2+1.05,w-.3): b.tile(x0+k,y+.3,zz,.3,3*H-.6,e,'dbrown')
    for xx in(x0-e,x0+w):
        for yy in(y,y+3*H-.3): b.tile(xx,yy,z0,e,.3,d,'dbrown')
        for k in(0,d/2-1.35,d/2+1.05,d-.3): b.tile(xx,y+.3,z0+k,e,3*H-.6,.3,'dbrown')
def townhouse(b,roof,wall,stone):
    b.slab(-3,0,-3,6,6,'dgray')
    b.walls(-3,P,-3,6,6,3,stone,{'f':[(1,1,0,2,'d'),(3,2,0+1,2,'w')],'b':[(2,2,1,2,'w')],'l':[(2,2,1,2,'w')]},'white','brown')
    y=P+3*H; b.slab(-3.5,y,-3.5,7,7,'dbrown'); y+=P
    timber(b,-3.5,y,-3.5,7,7,wall); y+=3*H
    b.gable(-4,y,-4,8,8,roof,wall,'z')
    b.box(-2.5,y+1.2,-2.5,1,4.8,1,'dred'); b.tile(-2.6,y+6,-2.6,1.2,.25,1.2,'dgray')
    b.flower(2.5,3.4,'pink'); b.flower(1.9,3.5,'red'); b.bush(3.5,3.5); b.lamp(-3.5,3.6)
tpl('old_home2a')(lambda b:townhouse(b,['dred','dred','red'],'white',['lgray','dgray','lgray']))
tpl('old_home2b')(lambda b:townhouse(b,['dgray','sblue','dgray'],'cream',['tan','dtan','tan']))
def tenement(b,brick,stone,roof):
    b.slab(-4,0,-3.5,8,7,'dgray'); y=P
    b.walls(-4,y,-3.5,8,7,3,stone,{'f':[(3,2,0,2,'d'),(1,1,1,2,'w'),(6,1,1,2,'w')],'b':[(1,2,1,2,'w'),(5,2,1,2,'w')],'l':[(2,2,1,2,'w')],'r':[(2,2,1,2,'w')]},'white','dgreen'); y+=3*H
    for k in range(2):
        b.slab(-4,y,-3.5,8,7,'white'); y+=P
        o=[(1,1,0,2,'w'),(3,2,0,2,'w'),(6,1,0,2,'w')]
        b.walls(-4,y,-3.5,8,7,3,brick,{'f':o,'b':o,'l':[(1,1,0,2,'w'),(5,1,0,2,'w')],'r':[(1,1,0,2,'w'),(5,1,0,2,'w')]},'white'); y+=3*H
    b.slab(-4.2,y,-3.7,8.4,7.4,'white',.3); y+=.3
    b.gable(-4,y,-3.5,8,7,roof,brick[0],'x')
    for x in(-3,2): b.box(x,y+1.2,-1.5,1,4.2,1,brick[0]); b.tile(x-.1,y+5.4,-1.6,1.2,.25,1.2,'lgray')
    b.lamp(-1.7,3.8); b.lamp(1.7,3.8)
tpl('old_home3a')(lambda b:tenement(b,['dred','dred','red'],['lgray','lgray','dgray'],['dgray','sblue']))
tpl('old_home3b')(lambda b:tenement(b,['tan','cream','tan'],['dtan','dtan','tan'],['dorange','brown','dorange']))
@tpl('old_shop')
def _(b): # market square with striped stalls
    b.slab(-4,0,-4,8,8,'dtan',.2)
    for i,(x,z,c) in enumerate(((-3.6,-3.4,'red'),(.6,-3.4,'blue'),(-3.6,.9,'green'),(.6,.9,'orange'))):
        for dx in(0,2.8):
            for dz in(0,1.8): b.tile(x+dx,.2,z+dz,.2,2.6+(.6 if dz==0 else 0),.2,'brown')
        b.box(x+.1,.2,z+1,2.8,1.0,1,'dorange'); b.tile(x,1.2,z+.9,3,.15,1.2,'tan')
        for k in range(6): b.add(SLOPE,x+k*.5+.25,2.75,z+1.1,.5,.75,2.4,c if k%2 else 'white',0)
        for k in range(5): b.cyl(x+.45+k*.55,1.35,z+1.45,.2,.28,('red','orange','lime','yellow','dred')[(k+i)%5])
    b.cyl(-.1,.2,-.1,.5,.6,'lgray'); b.lamp(-.1,-.1); b.cyl(3.5,.2,3.6,.45,1,'brown'); b.cyl(2.6,.2,3.7,.4,.9,'dorange')
@tpl('old_work',2)
def _(b): # smithy and workshop yard
    b.slab(-7.5,0,-7,15,14,'dtan',.2,n=5)
    b.slab(-7,.2,-6.5,9,8,'dgray')
    b.walls(-7,.6,-6.5,9,8,4,['lgray','dgray','dgray'],{'f':[(3,3,0,3,'G'),(1,1,1,3,'w'),(7,1,1,3,'w')],'l':[(2,2,1,3,'w'),(5,2,1,3,'w')],'b':[(2,2,1,3,'w'),(5,2,1,3,'w')],'r':[(5,2,1,3,'w')]},'dbrown','brown')
    b.gable(-7.5,.6+4*H,-7,10,9,['brown','dorange','brown'],'dorange','x')
    b.box(-6,.6+4*H+2,-5,2,H*5,2,'dred'); b.box(-5.75,.6+9*H+2,-4.75,1.5,H,1.5,'dgray')
    b.slab(3,.2,-6,4,7,'dbrown',.2)
    for x in(3,6.7):
        for z in(-6,.7): b.tile(x,.2,z,.3,3.6,.3,'dbrown')
    for k in range(7): b.add(SLOPE,5,3.7,-5.5+k,4.6,.8,1,'dorange',1)
    b.box(4.4,.4,-3.5,1.4,.9,.8,'dgray'); b.tile(4,1.3,-3.5,2.3,.5,.8,'black')
    for i in range(4):
        for j in range(4-i): b.add(CYL,-5+j*1.0+i*.5,.2+i*.85,4.3,.95,.95,3.6,'brown',4)
    for i,(x,z) in enumerate(((2,4),(3.2,4.4),(2.4,5.4),(5.6,3))): b.cyl(x,.2,z,.5,1.15,'dorange'); b.cyl(x,.55,z,.54,.12,'black'); 
    b.box(5,.2,4.6,2,1.2,2,'tan'); b.box(5.2,1.4,4.8,1.6,1.2,1.6,'dtan')
@tpl('old_farm',2)
def _(b):
    b.slab(-8,0,-8,16,16,'brown',.12,n=8)
    for i in range(7):
        z=-.4+i*1.15; b.tile(-7.4,.12,z,14.8,.22,.55,'dbrown')
        for k in range(13):
            x=-6.9+k*1.15
            if i<3: b.cyl(x,.34,z+.27,.09,.9,'straw'); b.cone(x,1.1,z+.27,.2,.6,'yellow')
            elif i<5: b.cyl(x,.34,z+.27,.34,.3,'lime'); b.cyl(x,.6,z+.27,.2,.2,'green')
            else: b.cyl(x,.3,z+.27,.27,.32,'orange'); b.cyl(x,.6,z+.27,.1,.25,'green')
    b.slab(-6,.12,-7.5,8,6,'dgray')
    b.walls(-6,.5,-7.5,8,6,3,['dred','red','dred'],{'f':[(2,4,0,3,'G')],'l':[(2,2,1,2,'w')],'r':[(2,2,1,2,'w')]},'white','brown')
    b.gable(-6.5,.5+3*H,-8,9,7,['dgray','dgray','sblue'],'dred','x')
    b.cyl(5,.12,-4.8,1.7,6,'lgray'); b.cyl(5,3,-4.8,1.76,.3,'dgray'); b.cone(5,6.12,-4.8,1.95,2.2,'dred')
    b.fence(-7.8,7.8,15.6,'x','brown'); b.fence(-7.8,-1,8.6,'z','brown'); b.fence(7.8,-1,8.6,'z','brown')
@tpl('old_water')
def _(b): # stone well
    b.slab(-3,0,-3,6,6,'dtan',.2,n=3)
    for k in range(2):
        for i in range(10):
            a=(i+k*.5)*math.pi/5; b.add(BOX,1.45*math.cos(a),.2+k*.9,1.45*math.sin(a),.85,.9,.85,('lgray','dgray')[(i+k)%2],0)
    b.cyl(0,.2,0,1.1,1.5,'water',WAT)
    for x in(-1.7,1.4): b.tile(x,.2,-.15,.3,4.2,.3,'dbrown')
    b.add(CYL,0,3.0,0,.3,.3,3.3,'brown',5); b.cyl(0,2.1,0,.05,1,'tan'); b.cyl(0,1.75,0,.36,.55,'dorange')
    b.gable(-2,4.4,-1.5,4,3,['dorange','brown'],'brown','x'); b.cyl(2.4,.2,1.6,.4,.7,'brown'); b.cyl(2.4,.5,1.6,.3,.42,'water',WAT); b.bush(-2.5,2.4); b.bush(-2.5,-2.4,'lime')
@tpl('old_power',2)
def _(b): # firewood yard
    b.slab(-7.5,0,-7.5,15,15,'dtan',.2,n=5)
    for x,z,n in((-6.6,-6,5),(-1.6,-6,4),(-6.6,.6,4)):
        for i in range(n):
            for j in range(n-i): b.add(CYL,x+j*.96+i*.48+.4,.2+i*.82,z+2,.92,.92,4.4,('brown','dorange','brown')[(i+j)%3],4)
    b.slab(3,.2,-6.5,4,5,'dgray')
    b.walls(3,.6,-6.5,4,5,3,['dorange','brown','dorange'],{'f':[(1,1,0,2,'d')],'l':[(1.5,2,1,2,'w')]},'tan','dgreen')
    b.gable(2.5,.6+3*H,-7,5,6,['dgray','dgray'],'dorange','z')
    b.cyl(.9,.2,3.3,.9,1.1,'dorange'); b.tile(.5,1.3,3.1,1.6,.12,.3,'steel',MET); b.tile(1.6,1.3,3.2,.12,.9,.12,'brown')
    for i in range(3):
        for j in range(5): b.box(2.8+j*.8,.2+i*.6,4.6,.7,.55,1.6,('tan','cream','tan')[(i+j)%3])
    b.tree(-6,5.6,1,0,'dgreen','pine'); b.tree(6.4,1,1.1,0,'dgreen','pine')
@tpl('old_clean')
def _(b): # windmill
    b.slab(-3,0,-3,6,6,'dgray')
    for i in range(8): b.cyl(0,P+i*H,0,2.6-.12*i,H,'white' if i%3 else 'cream')
    b.tile(-.6,P,2.2,1.2,2.6,.5,'brown'); b.tile(-.5,P+4.6,1.75,1,1.2,.5,'glass',WIN)
    y=P+8*H; b.cyl(0,y,0,2.1,.4,'dbrown'); b.cone(0,y+.4,0,2.0,2.6,'dred'); b.add(CYL,0,y+.6,1.9,.5,.5,1.6,'dbrown',4)
    b.spinner(0,y+.85,2.75,'sail'); b.cyl(-2.6,0,3,.42,.9,'tan'); b.cyl(-3.3,0,2.4,.42,.9,'dtan'); b.bush(3.2,3)
@tpl('old_health')
def _(b): # healer with herb garden
    b.slab(-3.5,0,-3.5,7,5,'dgray')
    b.walls(-3.5,P,-3.5,7,5,3,['white','cream','white'],{'f':[(3,1,0,2,'d'),(1,1,1,2,'w'),(5,1,1,2,'w')],'l':[(1.5,2,1,2,'w')],'r':[(1.5,2,1,2,'w')],'b':[(2,3,1,2,'w')]},'dgreen','dgreen')
    b.gable(-4,P+3*H,-4,8,6,['sgreen','dgreen','sgreen'],'white','x')
    b.tile(-.25,P+3*H+.6,2.02,.5,1.9,.16,'green'); b.tile(-.9,P+3*H+1.3,2.02,1.8,.5,.17,'green')
    for i in range(5):
        for j in range(2): b.flower(-3.2+i*1.1+(2.2 if i>1 else 0),2.5+j*.9,('pink','yellow','white','sky')[(i+j)%4])
    b.lamp(1.2,2.6)
@tpl('old_safety')
def _(b): # watchtower
    b.slab(-2.5,0,-2.5,5,5,'dgray'); 
    b.walls(-2.5,P,-2.5,5,5,9,['lgray','dgray','lgray'],{'f':[(2,1,0,2,'d'),(2,1,4,6,'w')],'l':[(2,1,4,6,'w')],'r':[(2,1,4,6,'w')],'b':[(2,1,4,6,'w')]},'dbrown','brown')
    y=P+9*H; b.slab(-3.5,y,-3.5,7,7,'brown',P,n=3.5); y+=P
    for i in range(7):
        if i%2==0:
            for z in(-3.5,2.5): b.box(-3.5+i,y,z,1,H,1,'lgray')
            if 0<i<6:
                for x in(-3.5,2.5): b.box(x,y,-3.5+i,1,H,1,'lgray')
    for x in(-2.4,2.1):
        for z in(-2.4,2.1): b.tile(x,y,z,.3,3.4,.3,'dbrown')
    b.cone(0,y+3.4,0,3.4,2.8,'dred'); b.cyl(0,y+2.2,0,.5,.7,'yellow',MET); b.cyl(0,y+6.1,0,.06,1.5,'black'); b.tile(0,y+6.8,-.04,1.1,.7,.08,'red')
    b.cyl(3.3,0,3,.4,.8,'brown'); b.cyl(3.3,.5,3,.32,.34,'water',WAT)
@tpl('old_school',2)
def _(b):
    b.slab(-6,0,-6,12,8,'dgray')
    o=[(1,2,1,3,'w'),(9,2,1,3,'w')]
    b.walls(-6,P,-6,12,8,4,['dred','red','dred'],{'f':o+[(5,2,0,3,'d')],'b':[(1,2,1,3,'w'),(5,2,1,3,'w'),(9,2,1,3,'w')],'l':[(3,2,1,3,'w')],'r':[(3,2,1,3,'w')]},'white','dgreen')
    y=b.gable(-6.5,P+4*H,-6.5,13,9,['dgray','sblue','dgray'],'dred','x')
    b.slab(-1.5,y-H,-3.5,3,3,'white',H); y+=.0
    for x in(-1.5,1.1):
        for z in(-3.5,-.9): b.tile(x,y,z,.4,2.4,.4,'white')
    b.cone(0,y+.9,-2,.55,.9,'yellow',MET); b.slab(-1.8,y+2.4,-3.8,3.6,3.6,'white',.3); b.cone(0,y+2.7,-2,1.9,2.4,'dgray')
    b.slab(-7.5,0,2.5,15,5,'tan',.12,n=5); b.fence(-7.6,7.7,6,'x'); b.fence(1.6,7.7,6,'x'); b.tree(-6,5,1.1); b.tree(6,5,1.1,0,'lime')
@tpl('old_park')
def _(b):
    b.slab(-1,0,-4,2,8,'tan',.12); b.slab(-4,0,-1,3,2,'tan',.12); b.slab(1,0,-1,3,2,'tan',.12)
    b.cyl(0,.12,0,2,.7,'lgray'); b.cyl(0,.5,0,1.7,.36,'water',WAT); b.cyl(0,.5,0,.35,1.7,'lgray'); b.cyl(0,2.1,0,.9,.3,'lgray'); b.cyl(0,2.3,0,.75,.14,'water',WAT); b.cone(0,2.4,0,.25,.6,'lgray')
    b.tree(-2.8,-2.8,1.05); b.tree(2.8,2.8,1.1,0,'lime'); b.tree(2.9,-2.7,.9,0,'dgreen','pine')
    for x,z,c in((-3.4,2,'red'),(-2.8,2.5,'yellow'),(-2.2,3.2,'pink'),(-3.5,3.2,'white'),(-2.9,3.6,'red'),(2,-3.6,'yellow'),(1.6,-2.2,'red')): b.flower(x,z,c)
@tpl('old_landmark',2)
def _(b): # cathedral
    b.slab(-7,0,-7.5,14,15,'lgray',n=5); y=P
    st=['tan','cream','tan','dtan']
    b.walls(-4,y,-7,8,11,8,st,{'l':[(1,2,2,6,'w'),(5,2,2,6,'w')],'r':[(1,2,2,6,'w'),(5,2,2,6,'w')],'b':[(3,2,3,7,'w')]},'lgray')
    b.gable(-4.5,y+8*H,-7.5,9,12,['sgreen','sgreen','dgreen'],'tan','z')
    for x in(-6,1):
        o={'f':[(2,1,2,5,'w'),(2,1,8,12,'w')],'l':[(2,1,8,12,'w')],'r':[(2,1,8,12,'w')],'b':[(2,1,9,12,'w')]}
        b.walls(x,y,2,5,5,13,st,o,'lgray'); b.slab(x-.25,y+13*H,1.75,5.5,5.5,'lgray',P,n=2.75)
        b.cone(x+2.5,y+13*H+P,4.5,2.5,8,'sgreen'); b.ball(x+2.5,y+13*H+P+8.2,4.5,.35,'yellow',MET)
        for dx in(0,4.4):
            for dz in(0,4.4): b.cone(x+.3+dx,y+13*H+P,2.3+dz,.35,1.6,'lgray')
    b.walls(-1,y,4,2,2,9,st,{'f':[(0,2,0,3,'d'),(0,2,4,7,'w')]},'yellow','dred')
    for x in(-5,4):
        for z in(-6,-3,0): b.box(x,y,z,1,4*H,1,'tan'); b.add(SLOPE,x+.5,y+4*H,z+.5,1,H,1,'lgray',3 if x<0 else 1)

# ---------------- NEW ERA ----------------
def house(b,wall,roof,accent,door):
    b.slab(-3.5,0,-3,7,6,'lgray')
    b.walls(-3.5,P,-3,7,6,3,wall,{'f':[(1,1,0,2,'d'),(3,3,1,2+0,'g')],'b':[(1,2,1,2,'w'),(4,2,1,2,'w')],'l':[(2,2,1,2,'w')],'r':[(2,2,1,2,'w')]},'white',door)
    b.gable(-4,P+3*H,-3.5,8,7,roof,wall,'x')
    b.box(1.5,P+3*H+1.4,-2.5,1,3,1,accent); b.slab(-3,0,3,2,1,'lgray',.15)
    b.bush(.2,3.5); b.bush(1.3,3.5,'lime'); b.bush(2.4,3.5); b.tile(3.3,0,3.4,.16,1,.16,'dgray'); b.tile(3.15,1,3.2,.45,.4,.6,'blue')
tpl('new_home1a')(lambda b:house(b,['white','white','cream'],['dgray','dgray','sblue'],'dred','red'))
tpl('new_home1b')(lambda b:house(b,['sky','sky','sky'],['dred','brown','dred'],'lgray','white'))
def flats(b,wall,bal,floors):
    b.slab(-3.5,0,-3.5,7,7,'dgray'); y=P
    b.walls(-3.5,y,-3.5,7,7,3,['dgray','lgray'],{'f':[(3,1,0,2,'d'),(.99,1.9,0,2,'g'),(4.1,1.9,0,2,'g')],'l':[(1,5,1,2,'g')],'r':[(1,5,1,2,'g')]},'black','azure'); y+=3*H
    for k in range(floors):
        b.slab(-3.7,y,-3.7,7.4,7.4,'white',P,n=3.7); y+=P
        w=[(1,2,0,2,'w'),(4,2,0,2,'w')]
        b.walls(-3.5,y,-3.5,7,7,2+0,wall if k%2==0 else 'white',{'f':w,'b':w,'l':w,'r':w},'dgray')
        b.tile(-3,y,3.5,2.8,.2,1,'lgray'); b.tile(-3,y+.2,4.35,2.8,.85,.12,bal,WAT if bal=='sky' else PLA)
        b.tile(.4,y,3.5,2.8,.2,1,'lgray'); b.tile(.4,y+.2,4.35,2.8,.85,.12,bal,WAT if bal=='sky' else PLA)
        y+=2*H
    b.slab(-3.5,y,-3.5,7,7,'lgray',P,n=3.5); y+=P; b.parapet(-3.5,y,-3.5,7,7,'white'); b.box(-1.5,y,-1.5,2,H,2,'lgray'); b.cyl(1.6,y,1.4,.7,.5,'dgray'); b.cyl(1.6,y,-1.6,.09,3,'black')
tpl('new_home2a')(lambda b:flats(b,'dorange','sky',4))
tpl('new_home2b')(lambda b:flats(b,'azure','white',5))
def tower(b,x0,z0,w,d,y,floors,frame,every=6,glass='glass'):
    for k in range(floors):
        b.slab(x0,y,z0,w,d,frame,P,n=4); y+=P; h=2.4
        for cx in(x0,x0+w-1):
            for cz in(z0,z0+d-1): b.tile(cx,y,cz,1,h,1,frame)
        for i in range(int((w-2)/2)):
            for z in(z0+.2,z0+d-.5): b.tile(x0+1+2*i+.04,y,z,1.92,h,.3,glass,WIN)
        for i in range(int((d-2)/2)):
            for x in(x0+.2,x0+w-.5): b.tile(x,y,z0+1+2*i+.04,.3,h,1.92,glass,WIN)
        b.tile(x0+.6,y,z0+.6,w-1.2,h,d-1.2,'dblue'); y+=h
    return y
@tpl('new_home3a')
def _(b):
    b.slab(-4,0,-4,8,8,'lgray'); y=tower(b,-3,-3,6,6,P,11,'white')
    b.slab(-3,y,-3,6,6,'white',P,n=3); y=tower(b,-2,-2,4,4,y+P,2,'lgray'); b.slab(-2,y,-2,4,4,'white',P); b.cyl(0,y+P,0,.12,3.5,'steel',MET); b.ball(0,y+P+3.6,0,.2,'red',LAMP)
    b.tree(-3.4,3.4,.6); b.tree(3.4,3.4,.6,0,'lime'); b.slab(-1.5,2.4,3,3,1,'dgray',.2)
@tpl('new_home3b')
def _(b): # brick-clad residential tower with a stepped crown
    b.slab(-4,0,-4,8,8,'lgray'); y=tower(b,-3.5,-3,7,6,P,8,'dorange',glass='sky')
    b.slab(-3.5,y,-3,7,6,'cream',P,n=3.5); y+=P; b.bush(-2.7,2.3,'green',y); b.bush(2.7,2.3,'lime',y); b.bush(0,2.4,'green',y)
    y=tower(b,-3,-3,6,4,y,3,'dorange',glass='sky'); b.slab(-3,y,-3,6,4,'cream',P,n=3); b.cyl(-1,y+P,-1,.9,2,'brown'); b.cone(-1,y+P+2,-1,1.05,1,'dgray'); b.tile(1,y+P,-2,1.2,1,1.4,'lgray')
    b.tree(-3.4,3.4,.6); b.tree(3.4,3.4,.6,0,'lime'); b.slab(-1.5,2.4,3,3,1,'dgreen',.2)
@tpl('new_shop')
def _(b):
    b.slab(-4,0,-4,8,8,'lgray',.2); b.walls(-4,.2,-4,8,6,4,['white','lgray','white'],{'f':[(1,2,0,2,'g'),(3,2,0,2,'d'),(5,2,0,2,'g')],'l':[(1,4,1,2,'g')],'r':[(1,4,1,2,'g')]},'dgray','azure')
    b.tile(-3.9,.2+2.55*H,2,7.8,1.3,.3,'red')
    for i in range(4): b.cyl(-2.4+i*1.6,.2+2.75*H,2.32,.1,.1,'white'); b.tile(-2.9+i*1.6,.2+2.75*H,2.3,1,.8,.14,'white')
    for k in range(8): b.add(SLOPE,-3.5+k,.2+1.75*H,2.7,1,.7,1.4,'red' if k%2 else 'white',0)
    b.slab(-4,.2+4*H,-4,8,6,'lgray'); b.parapet(-4,.6+4*H,-4,8,6,'red'); b.box(1,.6+4*H,-2.6,2,H,2,'lgray'); b.cyl(-1.8,.6+4*H,-1.2,.6,.6,'steel',MET)
    b.lamp(3.6,3.6); b.tile(-3.4,.2,3.1,1.8,.6,.6,'brown'); b.cyl(.3,.2,3.4,.3,.8,'dgreen')
@tpl('new_work',2)
def _(b): # factory
    b.slab(-7.5,0,-7.5,15,15,'dgray',.2,n=5)
    b.walls(-7,.2,-6.5,14,9,5,['lgray','lgray','sblue'],{'f':[(1,4,0,3,'G'),(9,4,0,3,'G'),(6,2,0,2,'d'),(1,4,3,4,'g'),(9,4,3,4,'g')],'b':[(2,4,2,4,'g'),(8,4,2,4,'g')],'l':[(2,5,2,4,'g')],'r':[(2,5,2,4,'g')]},'white','yellow')
    y=.2+5*H; b.slab(-7,y,-6.5,14,9,'dgray',P,n=4.67)
    for k in range(3): # saw-tooth roof
        x=-7+k*4.67; b.add(SLOPE,x+2.33,y+P,-2,4.6,2.4,9,'sblue',3); b.tile(x+4.5,y+P+.2,-6.4,.16,2,8.8,'glass',WIN)
    for x in(-5.4,-2.8):
        for i in range(8): b.cyl(x,.2+i*H*1.2,4.6,.85-.02*i,H*1.2,'white' if i in(5,7) else ('red' if i==6 else 'lgray'))
    for i,(x,z,c) in enumerate(((2,4,'blue'),(2,5.6,'orange'),(5,4,'green'),(5,5.6,'red'))): b.box(x-.8,.2,z,2.6,1.3,1.4,c)
    b.box(1.3,1.5,4,2.6,1.3,1.4,'yellow')
@tpl('new_farm',2)
def _(b): # greenhouse farm
    b.slab(-8,0,-8,16,16,'brown',.12,n=8)
    for g in range(2):
        x=-7.5+g*5.2; b.slab(x,.12,-7.5,4.6,9,'lgray',.3,n=4.6)
        for i in range(4):
            z=-7.5+i*2.25
            for xx in(x,x+4.4): b.tile(xx,.42,z+.06,.2,2.6,2.13,'glass',WAT)
            b.add(SLOPE,x+1.15,3.02,z+1.12,2.3,1.6,2.13,'glass',3,WAT); b.add(SLOPE,x+3.45,3.02,z+1.12,2.3,1.6,2.13,'glass',1,WAT)
        for r in range(3):
            for k in range(7): b.cyl(x+1+r*1.3,.42,-6.8+k*1.2,.36,.8,('lime','red','green')[r]); 
        b.tile(x,.42,1.35,4.6,2.6,.2,'glass',WAT)
    b.cyl(5.2,.12,-5,1.6,7,'steel',MET); b.cone(5.2,7.12,-5,1.7,1.2,'steel',MET); b.cyl(5.2,.12,-1.6,1.3,5,'steel',MET); b.cone(5.2,5.12,-1.6,1.4,1,'steel',MET)
    for i in range(4):
        z=2.7+i*1.3; b.tile(-7.4,.12,z,14.8,.22,.6,'dbrown')
        for k in range(13):
            x=-6.9+k*1.15
            if i%2: b.cyl(x,.34,z+.3,.09,1.0,'green'); b.cone(x,1.2,z+.3,.2,.7,'yellow')
            else: b.cyl(x,.34,z+.3,.34,.4,'lime')
@tpl('new_water')
def _(b): # water tower
    b.slab(-3,0,-3,6,6,'lgray')
    for x in(-2.1,2.1):
        for z in(-2.1,2.1):
            for i in range(6): b.cyl(x*(1-.03*i),P+i*H*1.25,z*(1-.03*i),.28,H*1.25,'steel',MET)
    for y in(3.4,6.6):
        for z in(-1.95,1.85): b.tile(-2,y,z,4,.2,.12,'steel',MET)
        for x in(-1.95,1.85): b.tile(x,y,-2,.12,.2,4,'steel',MET)
    b.cyl(0,P,0,.4,9,'lgray'); y=P+9; b.cyl(0,y,0,2.7,.5,'dgray')
    for i in range(3): b.cyl(0,y+.5+i*H,0,2.75,H,'azure' if i==1 else 'white')
    b.cone(0,y+.5+3*H,0,2.9,1.7,'azure'); b.ball(0,y+5.9,0,.2,'red',LAMP); b.box(1.6,P,1.4,1.4,1.6,1.4,'lgray')
@tpl('new_power',2)
def _(b): # gas power plant
    b.slab(-7.5,0,-7.5,15,15,'dgray',.2,n=5)
    for x in(-4,3.2):
        r=[3.1,2.85,2.6,2.4,2.3,2.25,2.3,2.4]
        for i,q in enumerate(r): b.cyl(x,.2+i*H,-3.6,q,H,'white' if i!=6 else 'red')
    b.walls(-7,.2,1.5,9,5,4,['lgray','sblue','lgray'],{'f':[(1,3,0,2,'G'),(5,3,1,3,'g')],'l':[(1,3,1,3,'g')]},'white','orange'); b.slab(-7,.2+4*H,1.5,9,5,'dgray',P,n=4.5)
    for i in range(9): b.cyl(-5.4,.6+4*H+i*H,4,.55,H,'red' if i%4==3 else 'white')
    for k in range(3):
        x=3.4+k*1.6; b.box(x,.2,3.2,1.3,1.5,1.6,'lgray'); 
        for z in(3.6,4.4): b.cyl(x+.65,1.7,z,.16,.9,'brown')
    b.tile(3,.2,5.8,4.6,1.1,.14,'yellow'); 
    for x in(3.2,7): b.tile(x,.2,2.4,.2,5,.2,'steel',MET)
    b.tile(3.2,5,2.4,4,.2,.2,'steel',MET)
@tpl('new_clean')
def _(b): # wind turbine
    b.slab(-2,0,-2,4,4,'lgray'); 
    for i in range(14): b.cyl(0,P+i*H*1.1,0,.62-.02*i,H*1.1,'white')
    y=P+14*H*1.1; b.tile(-.55,y,-1.4,1.1,1,2.4,'white'); b.spinner(0,y+.5,1.25,'blade'); b.box(1.8,0,1.6,1.6,1.6,1.2,'dgreen'); b.bush(-2.7,2.6); b.bush(-3,-2.4,'lime')
@tpl('new_health',2)
def _(b): # hospital
    b.slab(-7.5,0,-7,15,14,'lgray',.2,n=5)
    y=.2
    for k in range(4):
        o=[(1,3,1,2,'g'),(5,3,1,2,'g'),(9,3,1,2,'g')]
        f=o if k else [(1,3,0,2,'g'),(5,3,0,2,'g'),(9,3,0,2,'g')]
        b.walls(-6.5,y,-6,13,8,3,'white',{'f':f,'b':o,'l':[(1,5,1,2,'g')],'r':[(1,5,1,2,'g')]},'azure'); y+=3*H
        b.slab(-6.7,y,-6.2,13.4,8.4,'azure' if k in(0,3) else 'lgray',P,n=4.5); y+=P
    b.tile(-.5,y-4.4,2.02,1,3,.3,'red'); b.tile(-1.5,y-3.4,2.02,3,1,.31,'red')
    b.cyl(3.6,y,-2,2,.3,'dgray'); b.tile(2.8,y+.3,-3,.3,.06,2,'white'); b.tile(4.1,y+.3,-3,.3,.06,2,'white'); b.tile(2.8,y+.3,-2.15,1.6,.06,.3,'white'); b.box(-5.5,y,-5,3,H,3,'lgray')
    b.slab(-2.5,2.6,2,5,3.5,'white',.3,n=2.5); 
    for x in(-2.3,2): b.tile(x,.2,5,.3,2.4,.3,'steel',MET)
    b.tree(-6,5,.9); b.tree(6,5,.9); b.lamp(-4,6.4); b.lamp(4,6.4)
@tpl('new_safety')
def _(b): # fire station
    b.slab(-4,0,-4,8,8,'lgray',.2); b.walls(-4,.2,-3.5,8,6,5,['dred','red','dred'],{'f':[(1,2,0,3,'G'),(5,2,0,3,'G'),(1,2,3,4,'w'),(5,2,3,4,'w')],'l':[(2,2,2,4,'w')],'r':[(2,2,2,4,'w')]},'white','white')
    y=.2+5*H; b.slab(-4,y,-3.5,8,6,'lgray'); b.parapet(-4,y+P,-3.5,8,6,'white')
    b.walls(-4,y+P,-3.5,3,3,5,['dred','red'],{'f':[(1,1,2,4,'w')],'l':[(1,1,2,4,'w')]},'white'); b.slab(-4.2,y+P+5*H,-3.7,3.4,3.4,'white',P,n=3.4); b.cone(-2.5,y+2*P+5*H,-2,1.7,1.4,'dgray')
    b.cyl(2.5,y+P,-1,.45,.8,'red',LAMP); b.cyl(3.6,.2,3.6,.25,.9,'red'); b.cyl(3.6,1.1,3.6,.16,.2,'red')
@tpl('new_school',2)
def _(b):
    b.slab(-7.5,0,-7.5,15,15,'lgray',.2,n=5); y=.2
    for k in range(2):
        o=[(1,3,1,2,'g'),(10,3,1,2,'g')]+([(5,1.5,1,2,'g'),(7.5,1.5,1,2,'g')] if k else [(6,2,0,2,'d')])
        b.walls(-7,y,-6.5,14,7,3,['yellow','yellow','orange'] if k==0 else 'white',{'f':o,'b':[(1,3,1,2,'g'),(5.5,3,1,2,'g'),(10,3,1,2,'g')],'l':[(2,3,1,2,'g')],'r':[(2,3,1,2,'g')]},'dgray','blue'); y+=3*H
        b.slab(-7.2,y,-6.7,14.4,7.4,'white',P,n=4.8); y+=P
    b.cyl(0,y,-3,.9,.4,'blue')
    for i in range(6): b.add(SLOPE,-5+2*i,y,-4.6,1.8,.6,1.4,'dblue',0)
    b.slab(-7,.2,2,8,5,'green',.1,n=4); b.tile(-3.05,.3,2.1,.1,.02,4.8,'white')
    for x in(-6.9,.6): b.tile(x,.3,3.4,.1,1.2,.1,'white'); b.tile(x,.3,5.6,.1,1.2,.1,'white'); b.tile(x,1.5,3.4,.1,.1,2.3,'white')
    b.tree(3,5.6,1); b.tree(6,5.6,1,0,'lime'); b.cyl(3.5,.2,2.6,.08,5,'steel',MET); b.tile(3.5,4.3,2.56,1.6,.9,.08,'azure')
@tpl('new_park')
def _(b):
    b.slab(-4,0,-.75,8,1.5,'tan',.12); b.tree(-2.8,-2.7,1.1); b.tree(2.9,2.9,1,0,'lime'); b.tree(-3,3,.85)
    b.slab(0,.0,-3.8,3.8,2.9,'dtan',.12) # playground
    b.tile(.4,.12,-3.4,.2,2.2,.2,'red'); b.tile(1.5,.12,-3.4,.2,2.2,.2,'red'); b.tile(.4,.12,-2.3,.2,2.2,.2,'red'); b.tile(1.5,.12,-2.3,.2,2.2,.2,'red'); b.tile(.3,1.5,-3.5,1.5,.16,1.5,'yellow'); b.cone(1.05,2.3,-2.8,1.1,1,'blue')
    b.add(SLOPE,2.6,.12,-2.8,1.7,1.4,.8,'orange',1)
    b.tile(-1.2,.12,1.1,1.8,.5,.5,'brown'); b.tile(-1.2,.62,1.5,1.8,.6,.12,'brown'); b.lamp(.9,1.5)
    for x,z,c in((-.8,-2,'red'),(-1.2,-3,'yellow'),(0.6,2.6,'pink'),(-.6,3.4,'white'),(1.3,3.5,'yellow')): b.flower(x,z,c)
@tpl('new_landmark',2)
def _(b): # stepped skyscraper
    b.slab(-7.5,0,-7.5,15,15,'lgray',.3,n=5)
    y=tower(b,-6,-6,12,12,.3,4,'steel'); b.slab(-6,y,-6,12,12,'lgray',P); y+=P
    for x in(-5.4,5.4):
        for z in(-5.4,5.4): b.bush(x,z,'green',y,1.2)
    y=tower(b,-4,-4,8,8,y,8,'steel'); b.slab(-4,y,-4,8,8,'lgray',P); y=tower(b,-3,-3,6,6,y+P,5,'steel'); b.slab(-3,y,-3,6,6,'white',P,n=3); y+=P
    y=tower(b,-2,-2,4,4,y,2,'white'); b.cone(0,y,0,2,3,'steel',MET); b.cyl(0,y+2.6,0,.14,5,'steel',MET); b.ball(0,y+7.7,0,.25,'red',LAMP)
    for x,z in((-6.8,6.8),(6.8,6.8),(-6.8,-6.8),(6.8,-6.8)): b.tree(x,z,.7)
    b.slab(-3,2.9,6,6,1.3,'white',.3,n=3)

# ---------------- nature, people, vehicles ----------------
tpl('tree_oak')(lambda b:b.tree(0,0,1.15)); tpl('tree_lime')(lambda b:b.tree(0,0,1.05,0,'lime')); tpl('tree_pine')(lambda b:b.tree(0,0,1.3,0,'dgreen','pine'))
@tpl('rock')
def _(b):
    b.box(-1.5,0,-1,3,H,2,'dgray'); b.box(-1,H,-1,2,H,2,'lgray'); b.add(SLOPE,1.4,H,0,.8,H,2,'lgray',1); b.box(.5,0,1,2,.8,1,'lgray'); b.add(SLOPE,-.4,2*H,0,1.4,H,1.6,'lgray',0)
@tpl('person')
def _(b):
    b.cyl(-.13,0,0,.13,.55,'dblue'); b.cyl(.13,0,0,.13,.55,'dblue'); b.cone(0,.5,0,.36,1.0,'paint',PAINT); b.ball(0,1.55,0,.27,'nougat'); b.cyl(0,1.68,0,.27,.16,'dbrown')
@tpl('person_old')
def _(b):
    b.cyl(-.13,0,0,.13,.4,'brown'); b.cyl(.13,0,0,.13,.4,'brown'); b.cone(0,.3,0,.42,1.2,'paint',PAINT); b.ball(0,1.55,0,.27,'nougat'); b.cyl(0,1.68,0,.44,.07,'straw'); b.cyl(0,1.72,0,.26,.22,'straw')
def wheels(b,xs,zs,r,c='black'):
    for x in xs:
        for z in zs: b.add(CYL,x,0,z,2*r,2*r,.34,c,5); b.add(CYL,x+(.18 if x>0 else -.18),r*.5,z,r,r,.06,'steel',5,MET)
@tpl('car')
def _(b): # faces +z
    wheels(b,(-.75,.75),(-1.05,1.05),.34); b.tile(-.8,.28,-1.8,1.6,.55,3.6,'paint',PAINT); b.tile(-.68,.83,-1.2,1.36,.6,2,'glass',WAT); b.tile(-.72,1.4,-1.1,1.44,.14,1.7,'paint',PAINT)
    for x in(-.7,.4): b.tile(x,.45,1.78,.3,.2,.08,'lamp',LAMP); b.tile(x,.45,-1.86,.3,.18,.08,'red')
@tpl('van')
def _(b):
    wheels(b,(-.8,.8),(-1.3,1.3),.36); b.tile(-.85,.3,-2.2,1.7,1.9,3.1,'paint',PAINT); b.tile(-.8,.3,.95,1.6,.75,1.2,'paint',PAINT); b.tile(-.76,1.05,.92,1.52,.9,.8,'glass',WAT); b.tile(-.8,1.95,.9,1.6,.14,.8,'white')
    for x in(-.7,.4): b.tile(x,.5,2.13,.3,.2,.08,'lamp',LAMP)
@tpl('bus')
def _(b):
    wheels(b,(-.9,.9),(-2,2),.38); b.tile(-1,.3,-3,2,.9,6,'paint',PAINT); b.tile(-.95,1.2,-2.95,1.9,.95,5.9,'glass',WAT); b.tile(-1,2.15,-3,2,.3,6,'white')
    for z in(-2.9,-1.4,0,1.4,2.75): b.tile(-1,1.2,z,2,.95,.14,'white')
    for x in(-.85,.5): b.tile(x,.5,2.98,.35,.22,.08,'lamp',LAMP)
@tpl('cart')
def _(b):
    for x in(-.85,.85): b.add(CYL,x,0,-1.2,1.3,1.3,.16,'dorange',5); b.add(CYL,x*1.1,.45,-1.2,.4,.4,.12,'dbrown',5)
    b.tile(-.7,.7,-2.2,1.4,.2,2.2,'brown'); 
    for x in(-.75,.62): b.tile(x,.9,-2.2,.13,.55,2.2,'dorange')
    b.tile(-.7,.9,-2.25,1.4,.55,.13,'dorange')
    for i,(x,z) in enumerate(((-.3,-1.8),(.3,-1.6),(-.3,-1),(.3,-.7))): b.cyl(x,.9,z,.27,.6,'paint',PAINT)
    for x in(-.5,.42): b.tile(x,.85,0,.08,.1,2.2,'dbrown')
    b.tile(-.35,.85,.6,.7,.75,1.6,'brown') # horse
    for x in(-.28,.1):
        for z in(.7,1.9): b.tile(x,0,z,.18,.85,.18,'dbrown')
    b.tile(-.2,1.3,1.95,.4,.95,.45,'brown'); b.tile(-.2,1.95,2.15,.4,.4,.8,'brown'); b.tile(-.08,1.5,1.8,.16,.9,.2,'black'); b.tile(-.07,.9,.45,.14,.7,.16,'black')
@tpl('sail')
def _(b): # spins about z
    for k in range(4):
        for i in range(1,9):
            for j in range(2):
                a=k*math.pi/2; x=i*.62; y=.18+j*.55
                if (k%2)==0: s=1 if k==0 else -1; b.tile(min(s*x,s*(x+.55)),min(s*y,s*(y+.48)),-.05,.55,.48,.1,'cream')
                else: s=1 if k==1 else -1; b.tile(min(-s*y,-s*(y+.48)),min(s*x,s*(x+.55)),-.05,.48,.55,.1,'cream')
    b.tile(-5.7,-.1,-.14,11.4,.2,.2,'dbrown'); b.tile(-.1,-5.7,-.14,.2,11.4,.2,'dbrown'); b.add(CYL,0,-.35,.1,.7,.7,.4,'dred',4)
@tpl('blade')
def _(b): b.add(CONE,0,-.45,.25,.9,.9,.9,'white',4)  # hub; the blades are added in Blender

# ---------------- roads: one mesh for every neighbour mask (N=1,E=2,S=4,W=8) ----------------
def road(b,mask,era):
    new=era=='new'; h=.2; r=b.r
    n,e,s,w=[bool(mask&k) for k in(1,2,4,8)]
    if new: b.slab(-4,0,-4,8,8,'black',h,n=4)
    else:
        for i in range(8):
            for j in range(8):
                b.tile(-4+i+.03,0,-4+j+.03,.94,h+r.uniform(-.05,.05),.94,r.choice(['lgray','dgray','dgray','dtan','lgray']))
    side='lgray' if new else 'dtan'; k=1.4; t=.34
    for x,z in((-4,-4),(4-k,-4),(-4,4-k),(4-k,4-k)): b.tile(x,h,z,k,t,k,side)
    L=8-2*k
    def edge(x,z,ww,dd):
        m=2; long=max(ww,dd)
        for q in range(m): (b.tile(x+q*ww/m,h,z,ww/m,t,dd,side) if ww>dd else b.tile(x,h,z+q*dd/m,ww,t,dd/m,side))
    if not n: edge(-4+k,-4,L,k)
    if not s: edge(-4+k,4-k,L,k)
    if not w: edge(-4,-4+k,k,L)
    if not e: edge(4-k,-4+k,k,L)
    if new:
        def dash(x,z,a,c): b.tile(x,h,z,a,.02,c,'white')
        ns,ew=n or s,e or w; cross=sum((n,e,s,w))>=3
        if cross:
            for on,x,z,a,c in((n,-2.3,-3.7,.35,1),(s,-2.3,2.7,.35,1),(w,-3.7,-2.3,1,.35),(e,2.7,-2.3,1,.35)):
                if on:
                    for q in range(6): dash(x+(q*.85 if a<c else 0),z+(0 if a<c else q*.85),a,c)
        else:
            if n: dash(-.1,-3.4,.2,1.4); dash(-.1,-1,.2,1)
            if s: dash(-.1,2,.2,1.4); dash(-.1,0,.2,1)
            if w: dash(-3.4,-.1,1.4,.2); dash(-1,-.1,1,.2)
            if e: dash(2,-.1,1.4,.2); dash(0,-.1,1,.2)
    if mask in(5,10): # street lamps on straight pieces
        for sgn in(1,): 
            x,z=(sgn*3.3,0) if mask==5 else(0,sgn*3.3)
            b.cyl(x,h+t,z,.1,3.4,'black'); b.cyl(x,h+t+3.4,z,.22,.42,'lamp',LAMP); b.cone(x,h+t+3.8,z,.3,.24,'black')
for m in range(16):
    for era in('old','new'): tpl(f'road_{era}_{m}')(lambda b,m=m,era=era:road(b,m,era))

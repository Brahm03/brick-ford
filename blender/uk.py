"""United Kingdom. Old: thatch, half-timber, Georgian and Victorian brick. New: semis, terraces, council towers and glass by the river."""
import math
from kit import *
from town import tpl,tower,timber
from wonders import flag
from uz import band
import extras as X
RB=['lbrick','dred','lbrick']; YB=['tan','cream','dtan']
def chimney(b,x,y,z,h,c='lbrick',pots=2):
    b.box(x,y,z,1,h,1,c); b.tile(x-.1,y+h,z-.1,1.2,.22,1.2,'stone'); [b.cyl(x+.25+q*.5,y+h+.2,z+.5,.18,.55,'dorange') for q in range(pots)]
def bay(b,x,y,z,n,c,w=2.2,trim='white'):
    """Bay window, n storeys, front face at z."""
    b.tile(x,y,z,w,.9,1,c)
    for k in range(n): yy=y+.9+k*3.6; b.tile(x+.1,yy,z,w-.2,2,.85,'dblue'); [b.tile(x+.15+q*(w-.3)/3+.04,yy,z+.8,(w-.3)/3-.08,1.9,.12,'glass',WIN) for q in range(3)]; [b.tile(x+q*(w-.16)/3,yy,z+.78,.16,2,.2,trim) for q in range(4)]; b.tile(x-.08,yy+2,z,w+.16,.25,1.1,trim); (b.tile(x,yy+2.25,z,w,1.35,1,c) if k<n-1 else None)
    return y+.9+(n-1)*3.6+2.25
def rail(b,x0,z,w,c='black'): b.tile(x0,1.0,z,w,.08,.1,c); [b.tile(x0+q*.42,.2,z,.08,1,.08,c) for q in range(int(w/.42)+1)]
def phonebox(b,x,z,y=.2): b.tile(x,y,z,.9,2.3,.9,'red'); b.tile(x+.12,y+.45,z+.86,.66,1.4,.08,'glass',WIN); b.tile(x+.84,y+.45,z+.12,.08,1.4,.66,'glass',WIN); [b.tile(x+.12,y+.45+q*.46,z+.9,.66,.07,.06,'red') for q in range(1,3)]; b.tile(x-.05,y+2.3,z-.05,1,.2,1,'red'); b.tile(x+.1,y+2.02,z+.88,.7,.2,.06,'white')
def postbox(b,x,z): b.cyl(x,.2,z,.3,.12,'black'); b.cyl(x,.3,z,.28,1.1,'red'); b.cyl(x,1.4,z,.33,.18,'red'); b.tile(x-.15,1.1,z+.25,.3,.07,.06,'black')
@tpl('uk_old_home1a')
def _(b): # thatched cottage
    b.slab(-3.9,0,-3.9,7.8,7.8,'green',.2,studs=True,n=3.9); y=.2; b.walls(-3.5,y,-3.2,7,5,3,['white','cream','white'],{'f':[(1,1,1,2,'w'),(3,1,0,2,'d'),(5,1,1,2,'w')],'l':[(2,1,1,2,'w')],'r':[(2,1,1,2,'w')],'b':[(2,1,1,2,'w'),(4,1,1,2,'w')]},'dbrown','dgreen'); b.gable(-3.9,y+3*H-.2,-3.9,7.8,6.6,['straw','straw','dtan'],'white','x')
    for x in(-2.3,1.3): b.tile(x,y+3*H+.4,1.4,1.1,1,.9,'white'); b.tile(x+.15,y+3*H+.5,2.24,.8,.75,.1,'glass',WIN); b.add(SLOPE,x+.55,y+3*H+1.4,1.6,1.4,.7,1.7,'straw',0)
    chimney(b,2.6,y+3*H+1.6,-1.1,3.2,'stone',1); b.tile(-3.8,.2,3.4,3.1,.8,.4,'lgray'); b.tile(.8,.2,3.4,3,.8,.4,'lgray'); b.tile(-.6,.2,1.9,1.2,.08,2,'stone')
    for k in range(6): b.flower(-3.5+k*.45,2.6,('pink','red','white')[k%3],.2); b.flower(1+k*.45,2.6,('pink','yellow','white')[k%3],.2)
@tpl('uk_old_home1b')
def _(b): # stone cottage
    b.slab(-3.7,0,-3.7,7.4,7.4,'green',.2,studs=True,n=3.7); y=.2; b.walls(-3.2,y,-3.2,6.4,5.4,4,['stone','lgray','dtan','stone'],{'f':[(1,1,1,2,'w'),(2.7,1,0,2,'d'),(4.4,1,1,2,'w')],'l':[(2,1,1,2,'w')],'r':[(2,1,1,2,'w')]},'white','blue'); b.gable(-3.5,y+4*H,-3.5,7,6,['dgray','sblue','dgray'],['stone','lgray'],'x'); chimney(b,-3.1,y+4*H+1,-1,3.4,'stone'); chimney(b,2.1,y+4*H+1,-1,3.4,'stone')
    b.add(SLOPE,.05,y+2.6,2.7,1.8,.7,1.2,'sblue',0); b.fence(-3.6,3.6,2.4,'x','white'); b.fence(1.2,3.6,2.4,'x','white'); b.bush(-2.6,2.8,'green',.2); b.bush(2.6,2.8,'lime',.2)
@tpl('uk_old_home2a')
def _(b): # Tudor house, jettied floors
    b.slab(-3.7,0,-3.6,7.4,7.2,'dgray',.2); y=.2; b.walls(-3.2,y,-3.2,6.4,5.6,3,['stone','lgray'],{'f':[(1,1,1,2,'w'),(2.7,1,0,2,'d'),(4.4,1,1,2,'w')]},'dbrown','brown'); y+=3*H; b.slab(-3.6,y,-3.4,7.2,6.8,'dbrown',.3,n=3.6); timber(b,-3.5,y+.3,-3.3,7,6.6); y+=.3+3*H; b.slab(-3.8,y,-3.5,7.6,7.4,'dbrown',.3,n=3.8)
    for x in(-3.7,0): b.gable(x,y+.3,-3.5,3.7,7.2,['dorange','brown','dorange'],'white','z')
    for x in(-1.85,1.85): b.tile(x-.5,y+.5,3.2,1,1.1,.14,'glass',WIN); b.tile(x-1.4,y+.3,3.2,2.8,.2,.18,'dbrown')
    chimney(b,-.5,y+.5,-1.6,5.4,'lbrick',2); b.lamp(3.2,3.5)
@tpl('uk_old_home2b')
def _(b): # brick terrace pair
    b.slab(-3.9,0,-3.8,7.8,7.6,'dgray',.2); y=.2; w=[(1,1,4,6,'w'),(2.6,.8,4,6,'w'),(4.4,.8,4,6,'w'),(6,1,4,6,'w')]; b.walls(-3.9,y,-3.4,7.8,5.4,6,RB,{'f':w+[(2.5,1,0,2,'d'),(4.4,1,0,2,'d')],'b':w},'white','dblue')
    for x in(-3.7,1.5): y2=bay(b,x,y,2,1,'stone')
    b.slab(-4,y+6*H,-3.6,8,5.9,'stone',.3,n=4); b.gable(-3.9,y+6*H+.3,-3.6,7.8,5.8,['sblue','dgray','sblue'],'lbrick','x'); chimney(b,-.5,y+6*H+1.6,-1.2,3,'lbrick',2); rail(b,-3.8,3.6,2.4); rail(b,1.5,3.6,2.4)
def georgian(b,c,door,n=4):
    b.slab(-3.9,0,-3.8,7.8,7.6,'stone',.3); y=.3; b.walls(-3.7,y,-3.6,7.4,6,3,'white',{'f':[(.8,1,0,2,'w'),(2.6,1,0,2,'w'),(5.2,1.2,0,2,'d')]},'white',door); y+=3*H; b.slab(-3.85,y,-3.75,7.7,6.4,'white',.25,n=3.85); y+=.25
    for k in range(n):
        h=3 if k<2 else 2; w=[(.8,1,0,h-1 if h==3 else 1.6,'w'),(3.2,1,0,h-1 if h==3 else 1.6,'w'),(5.6,1,0,h-1 if h==3 else 1.6,'w')]; w=[(a,b_,0,2 if h==3 else 1,'w') for a,b_,_,_,_ in w]; b.walls(-3.7,y,-3.6,7.4,6,h,c,{'f':w,'b':w,'l':[(2.4,1,0,1,'w')],'r':[(2.4,1,0,1,'w')]},'white')
        if k==0: b.tile(-3.4,y-.1,2.4,6.8,.16,.8,'white'); b.tile(-3.4,y+.7,3.1,6.8,.08,.08,'black'); [b.tile(-3.4+q*.56,y,3.1,.07,.75,.07,'black') for q in range(13)]
        y+=h*H
    b.slab(-3.9,y,-3.8,7.8,6.5,'white',.4,n=3.9); b.parapet(-3.7,y+.4,-3.6,7.4,6,'white'); b.gable(-3.2,y+.4,-3.2,6.4,4.6,['sblue','dgray'],c if isinstance(c,str) else c[0],'x')
    chimney(b,-3.6,y+.8,-1.6,3,'lbrick',2); chimney(b,2.6,y+.8,-1.6,3,'lbrick',2); b.tile(1.3,3.1,2.35,1.6,.6,.16,'white'); rail(b,-3.8,3.7,4.6); [b.cyl(x,.3,2.8,.17,2.7,'white') for x in(1.35,2.95)]; b.tile(1.1,3,2.4,2.1,.25,.8,'white')
tpl('uk_old_home3a')(lambda b:georgian(b,['white','cream','white'],'black'))
tpl('uk_old_home3b')(lambda b:georgian(b,YB,'dred'))
@tpl('uk_old_shop')
def _(b): # Victorian shops with bow windows
    b.slab(-4,0,-4,8,8,'stone',.2); y=.2
    for x0,c,br,sg in((-3.9,'dgreen',RB,'cream'),(0,'dred',['tan','dtan'],'yellow')):
        b.walls(x0,y+3*H,-3.6,3.9,5.8,4,br,{'f':[(.6,1,0,2,'w'),(2.2,1,0,2,'w')],'b':[(.6,1,0,2,'w'),(2.2,1,0,2,'w')]},'white'); b.tile(x0+.1,y,-3.5,3.7,3*H,5.3,c); b.tile(x0+.25,y,1.7,2.3,.8,1,c); b.tile(x0+.35,y+.8,1.75,2.1,1.7,.8,'dblue'); [b.tile(x0+.4+q*.69,y+.85,2.5,.6,1.55,.1,'glass',WIN) for q in range(3)]; b.tile(x0+.2,y+2.5,1.7,2.4,.2,1.1,c)
        b.tile(x0+2.8,y,1.78,.85,2.4,.12,'glass',WIN); b.tile(x0,y+2.75,1.8,3.9,.85,.5,sg); [b.tile(x0+.5+q*.5,y+3,2.28,.3,.4,.06,c) for q in range(6)]; b.gable(x0,y+7*H,-3.7,3.9,6,['sblue','dgray'],br[0],'z')
    chimney(b,-.5,y+7*H+.6,-2,3.2,'lbrick',2); b.lamp(3.6,3.5); b.box(-3.6,.2,3,1.1,.6,.7,'dorange'); [b.ball(-3.35+q*.36,1,3.35,.18,('red','lime','orange')[q]) for q in range(3)]
@tpl('uk_old_work',2)
def _(b): # cotton mill
    b.slab(-7.7,0,-7.7,15.4,15.4,'dgray',.2,n=3.85); y=.2; w=[(k,1.2,c,c+2,'w') for c in(1,4,7,10) for k in(1,3,5,7,9)]
    b.walls(-7.2,y,-7,11.4,8,13,RB,{'f':[q for q in w if q[:3]!=(5,1.2,1)]+[(4.8,1.8,0,3,'G')],'b':w,'l':[(k,1.2,c,c+2,'w') for c in(1,4,7,10) for k in(1,3.4,5.6)],'r':[(k,1.2,c,c+2,'w') for c in(1,4,7,10) for k in(1,3.4,5.6)]},'stone','dgreen')
    for q in(3,6,9): b.tile(-7.25,y+(q+.75)*H,.95,11.5,.25,.2,'cream')
    b.slab(-7.4,y+13*H,-7.2,11.8,8.4,'stone',.4,n=3.94); b.gable(-7.2,y+13*H+.4,-7,11.4,4,['sblue','dgray'],'lbrick','x'); b.gable(-7.2,y+13*H+.4,-3,11.4,4,['sblue','dgray'],'lbrick','x')
    for i in range(18): b.cyl(6,y+i*1.5,-4.6,1.35-.035*i,1.5,'lbrick' if i%6 else 'dred')
    b.cyl(6,y+27,-4.6,.95,.5,'dgray'); b.tile(-7.4,y,2,15,1.1,.25,'stone') if False else None; b.tile(-7.7,.12,4.4,15.4,.2,3.2,'water',WAT); b.slab(-7.7,.1,3.9,15.4,.5,'stone',.5,n=3.85)
    b.tile(-5,.3,5.1,6.4,.6,1.7,'dgreen'); b.tile(-4.6,.9,5.25,3.6,.8,1.4,'red'); b.tile(1.4,.3,5.4,.8,.5,1.1,'dgreen'); b.cyl(-.4,.9,5.95,.18,.9,'black'); [b.box(2+k*1.5,.2,1.6+(k%2),1.1,1,1.1,'dorange') for k in range(3)]; b.tree(6.6,2.6,.7)
@tpl('uk_old_workb',2)
def _(b): # pottery with bottle kilns
    b.slab(-7.7,0,-7.7,15.4,15.4,'dtan',.2,n=3.85); y=.2; w=[(1,1,1,2,'w'),(3,1,1,2,'w'),(7,1,1,2,'w'),(9,1,1,2,'w'),(1,1,4,5,'w'),(3,1,4,5,'w'),(5,1,4,5,'w'),(7,1,4,5,'w'),(9,1,4,5,'w')]
    b.walls(-7.2,y,-7.2,11,5.4,6,RB,{'f':w+[(4.8,1.6,0,3,'G')],'b':w},'white','dblue'); b.gable(-7.4,y+6*H,-7.5,11.4,6,['sblue','dgray'],'lbrick','x'); chimney(b,-6,y+6*H+1,-5,3.4); chimney(b,2,y+6*H+1,-5,3.4)
    for x,z,s in((-4.6,2,1),(1.2,2.4,1.1),(5.6,-4.4,.95)):
        rs=[2.1,2.3,2.35,2.25,2,1.65,1.3,1.02,.85,.76,.74]
        for i,r in enumerate(rs): b.cyl(x,y+i*1.05*s,z,r*s,1.05*s,RB[i%3])
        for q in(2,5,8): b.cyl(x,y+q*1.05*s,z,(rs[q]+.07)*s,.14,'black')
        b.cyl(x,y+11.55*s,z,.86*s,.3,'dgray'); b.tile(x-.55*s,y,z+2.1*s,1.1*s,1.7*s,.35,'black')
    for j in range(2): b.tile(2.8,.9+j*.9,5.6,4.4,.12,1.2,'dorange'); [b.cyl(3.2+k*.85,1.02+j*.9,6.2,.28,.45,('white','blue')[(k+j)%2]) for k in range(5)]
    [b.tile(x,.2,z,.16,2.4,.16,'brown') for x in(2.8,7) for z in(5.6,6.6)]; [b.box(-6.8+k*1.4,.2,5.8,1.1,.9,1.1,'dorange') for k in range(3)]; b.tree(6.4,1.6,.8)
@tpl('uk_old_tavern')
def _(b): # the pub
    b.slab(-4,0,-4,8,8,'stone',.2); y=.2; b.walls(-3.6,y,-3.6,7.2,5.8,3,'dgreen',{'f':[(.8,2,1,2.5,'w'),(3.1,1,0,2,'d'),(4.4,2,1,2.5,'w')],'l':[(2,2,1,2,'w')],'r':[(2,2,1,2,'w')]},'cream','dred'); y+=3*H; b.tile(-3.75,y-.7,2.1,7.5,.7,.35,'black'); [b.tile(-2.6+q*.62,y-.55,2.42,.36,.42,.07,'yellow',MET) for q in range(9)]; b.slab(-3.9,y,-3.8,7.8,6.6,'dbrown',.25,n=3.9)
    timber(b,-3.7,y+.25,-3.7,7.4,6.4); y+=.25+3*H; b.gable(-4,y,-4,8,7,['dorange','brown','dorange'],'white','x'); chimney(b,-3.2,y+1,-1.6,3.8); chimney(b,2.2,y+1,-1.6,3.8)
    b.tile(2.9,5.6,2.6,.14,.14,1.3,'black'); b.tile(2.86,4,2.9,.22,1.5,1,'red'); b.tile(2.83,4.3,3.1,.28,.9,.6,'yellow',MET); [b.ball(x,2.95,2.75,.34,c) for x,c in((-3,'pink'),(-.9,'red'),(.7,'pink'))]; b.tile(-3.2,.75,3.1,2.2,.14,.8,'dorange'); [b.tile(x,.2,3.2,.16,.6,.6,'brown') for x in(-2.9,-1.5)]; [b.cyl(x,.89,3.5,.13,.34,'yellow') for x in(-2.6,-1.8)]; b.cyl(3.1,.2,3.4,.38,.95,'dorange')
@tpl('uk_old_school',2)
def _(b): # Gothic school
    b.slab(-7.7,0,-7.7,15.4,15.4,'stone',.2,n=3.85); y=.2; w=[(1,1.4,1,4,'w'),(3.4,1.4,1,4,'w'),(9.2,1.4,1,4,'w'),(11.6,1.4,1,4,'w')]
    b.walls(-7,y,-6.6,14,6.4,6,['stone','dtan','stone','lgray'],{'f':w,'b':w,'l':[(2.4,1.4,1,4,'w')],'r':[(2.4,1.4,1,4,'w')]},'cream'); b.gable(-7.3,y+6*H,-6.9,14.6,7,['sblue','dgray','sblue'],['stone','dtan'],'x'); b.walls(-1.9,y,-1.6,3.8,3.8,13,['stone','dtan','stone'],{'f':[(1.1,1.6,0,3,'d'),(1.2,1.4,4,7,'w'),(1.4,1,9,11,'w')],'l':[(1.4,1,9,11,'w')],'r':[(1.4,1,9,11,'w')]},'cream','dred')
    yy=y+13*H; b.slab(-2.1,yy,-1.8,4.2,4.2,'cream',.35,n=2.1); [b.cone(x,yy+.35,z,.34,1.6,'stone') for x in(-1.7,1.7) for z in(-1.4,2)]; b.cone(0,yy+.35,.3,1.6,5,'sblue'); b.ball(0,yy+5.5,.3,.2,'yellow',MET); b.add(CYL,0,yy-3.4+.2,2.22,1.4,1.4,.12,'white',4)
    for x in(-7.2,-2.5,1.9,6.6): b.tile(x,y,-.3,.6,4*H,.7,'stone')
    b.tile(-7,.2,3,5.4,.08,3.6,'dgray'); [b.tile(-6.4+(k%3)*1.2,.27,3.3+(k//3)*1.2,1,.03,1,('white','dgray')[k%2]) for k in range(9)]; rail(b,-7.4,7.2,5.8); rail(b,1.8,7.2,5.4); [b.tile(x,.2,7,.5,1.8,.5,'stone') for x in(-1.6,1.1)]; b.tree(4.8,4.4,1); b.tree(6.6,1.6,.7)
@tpl('uk_old_landmark',2)
def _(b): # Gothic abbey
    b.slab(-7.7,0,-7.7,15.4,15.4,'lgray',.3,n=3.85); y=.3; st=['stone','cream','dtan','stone']
    b.walls(-3.6,y,-7.2,7.2,11.6,10,st,{'l':[(k,1.2,4,8,'w') for k in(1,3.4,5.8,8.2)],'r':[(k,1.2,4,8,'w') for k in(1,3.4,5.8,8.2)],'b':[(2.2,2.8,3,8,'w')]},'cream'); b.gable(-3.9,y+10*H,-7.5,7.8,12.4,['sblue','dgray','sblue'],'stone','z')
    for s in(-1,1):
        b.slab(-6.4 if s<0 else 3.6,y,-6.4,2.8,10,'stone',3.4,n=2.8); [b.add(SLOPE,s*5,y+3.4,-5.4+k*2,2.8,1.4,2,'sblue',3 if s<0 else 1) for k in range(5)]; [b.tile(s*6.4-.06,y+1,-5.8+k*2.4,.14,1.6,1,'glass',WIN) for k in range(4)]
        for k in range(5): z=-6.6+k*2.4; b.tile(s*6.6-.4,y,z,.8,6.4,.7,'cream'); b.cone(s*6.6,y+6.4,z+.35,.35,1.3,'cream'); [b.tile(s*(6.2-q*.62)-.4,y+5.6+q*.75,z+.1,.8,.5,.5,'stone') for q in range(4)]
        x=s*3.9; b.walls(x-1.9,y,3.4,3.8,3.8,17,st,{'f':[(1.3,1.2,3,7,'w'),(1.3,1.2,9,11,'w'),(1.2,1.4,13,16,'w')],'l':[(1.3,1.2,13,16,'w')],'r':[(1.3,1.2,13,16,'w')],'b':[(1.3,1.2,13,16,'w')]},'cream'); yy=y+17*H; b.slab(x-2.05,yy,3.25,4.1,4.1,'cream',.4,n=2.05); [b.cone(x+dx,yy+.4,5.3+dz,.42,3.2,'cream') for dx in(-1.6,1.6) for dz in(-1.6,1.6)]; b.parapet(x-1.9,yy+.4,3.4,3.8,3.8,'stone')
        for q in(8,12): b.tile(x-2,y+q*H,7.1,4,.3,.25,'cream')
    b.walls(-2,y,5,4,1.4,11,st,{'f':[(1,2,0,3,'d')]},'cream','dred'); b.add(CYL,0,y+5.2*H,6.4,2.9,2.9,.16,'cream',4); b.add(CYL,0,y+5.2*H+.25,6.5,2.4,2.4,.12,'glass',4,WIN); [b.tile(-1.2+.0,y+5.2*H+1.4-.05,6.6,2.4,.1,.08,'cream'),b.tile(-.05,y+5.2*H+.25,6.6,.1,2.4,.08,'cream')]; b.gable(-2.2,y+11*H,4.8,4.4,1.8,'stone','stone','z')
    b.tree(-7,.6,.01+.4) if False else None
@tpl('uk_old_wonder',2)
def _(b): # clock tower and parliament hall
    b.slab(-7.7,0,-7.7,15.4,15.4,'lgray',.3,n=3.85); y=.3; go=['tan','cream','tan']
    b.walls(-7.2,y,-6.6,10.4,8,7,go,{'f':[(k,1,c,c+2,'w') for c in(1,4) for k in(1,2.8,4.6,6.4,8.2)],'b':[(k,1,c,c+2,'w') for c in(1,4) for k in(1,2.8,4.6,6.4,8.2)],'l':[(k,1,c,c+2,'w') for c in(1,4) for k in(1,3.4,5.8)]},'cream')
    for k in range(7): x=-7.2+k*1.72; b.tile(x-.2,y,1.4,.45,8.2,.35,'cream'); b.cone(x,y+8.2,1.55,.26,1.7,'cream')
    b.slab(-7.4,y+7*H,-6.8,10.8,8.4,'cream',.35,n=3.6); b.gable(-7.2,y+7*H+.35,-6.6,10.4,8,['sgreen','sgreen','sblue'],'tan','x'); b.cone(-2,y+7*H+4.4,-2.6,1.1,4.6,'sgreen'); b.ball(-2,y+7*H+9.2,-2.6,.2,'yellow',MET)
    for x,z in((-7.2,1.2),(-7.2,-6.4)): b.cyl(x+.1,y,z,.8,11,'tan'); b.cone(x+.1,y+11,z,.9,2.6,'sgreen')
    tx,tz=4.6,1.6
    for k in range(9):
        yy=y+k*2.4; b.tile(tx-1.9,yy,tz-1.9,3.8,2.4,3.8,'tan' if k%2 else 'cream')
        for q in(-1.15,0,1.15):
            for z in(tz+1.88,tz-2): b.tile(tx+q-.22,yy+.25,z,.44,1.9,.12,'brown')
            for x in(tx+1.88,tx-2): b.tile(x,yy+.25,tz+q-.22,.12,1.9,.44,'brown')
        b.tile(tx-2,yy+2.2,tz-2,4,.2,4,'cream')
    yy=y+21.6; b.tile(tx-2.2,yy,tz-2.2,4.4,4.2,4.4,'cream')
    for z,rt in((tz+2.2,4),(tz-2.34,4)): b.add(CYL,tx,yy+.35,z+.07,3.5,3.5,.14,'yellow',4,MET); b.add(CYL,tx,yy+.55,z+(.12 if z>tz else .02),3.1,3.1,.14,'white',4,LAMP)
    for x in(tx+2.27,tx-2.27): b.add(CYL,x,yy+.35,tz,3.5,3.5,.14,'yellow',5,MET); b.add(CYL,x+(.05 if x>tx else -.05),yy+.55,tz,3.1,3.1,.14,'white',5,LAMP)
    b.tile(tx-.07,yy+2.05,tz+2.42,.14,1.3,.06,'black'); b.tile(tx-.07,yy+2.05,tz+2.42,.95,.14,.06,'black'); b.tile(tx+2.42,yy+2.05,tz-.07,.06,1.3,.14,'black'); b.tile(tx+2.42,yy+2.05,tz-.95,.06,.14,.95,'black')
    [b.cone(tx+dx,yy+4.2,tz+dz,.35,1.8,'cream') for dx in(-1.9,1.9) for dz in(-1.9,1.9)]; [b.tile(tx+q-.15,yy+4.2,tz-1.5,.3,1.9,3,'cream') for q in(-1.35,-.45,.45,1.35)]; b.tile(tx-1.3,yy+4.2,tz-1.3,2.6,1.9,2.6,'dblue'); b.tile(tx-1.9,yy+6.1,tz-1.9,3.8,.35,3.8,'yellow',MET)
    for i in range(5): r=1.75-.33*i; b.tile(tx-r,yy+6.45+i*1.2,tz-r,2*r,1.2,2*r,'sgreen' if i%2 else 'dgray')
    b.cone(tx,yy+12.4,tz,.3,2.2,'yellow',MET); b.tile(-7.7,.2,4.6,15.4,.2,3,'water',WAT); b.slab(-7.7,.1,4.1,15.4,.5,'stone',.7,n=3.85); flag(b,-2,y+7*H+9,-2.6,3,'red') if False else None; b.lamp(-6,3.4); b.lamp(-1,3.4)
@tpl('uk_old_safety')
def _(b): # Victorian fire station with a drill tower
    b.slab(-3.9,0,-3.9,7.8,7.8,'stone',.2); y=.2; b.walls(-3.7,y,-3.5,5.2,6.4,6,RB,{'f':[(.7,1.8,0,3,'G'),(2.9,1.8,0,3,'G'),(.8,1,4,5,'w'),(3.2,1,4,5,'w')],'l':[(2.6,1,1,2,'w'),(2.6,1,4,5,'w')]},'stone','red'); b.gable(-3.9,y+6*H,-3.8,5.6,7,['sblue','dgray'],'lbrick','z'); b.walls(1.3,y,-3.5,2.4,2.8,12,RB,{'f':[(.7,1,3,4,'w'),(.7,1,6,7,'w'),(.7,1,9,11,'w')],'r':[(.9,1,3,4,'w'),(.9,1,9,11,'w')]},'stone'); b.slab(1.1,y+12*H,-3.7,2.8,3.2,'stone',.4); b.cone(2.5,y+12*H+.4,-2.1,1.4,3,'sgreen'); b.ball(2.5,y+12*H+3.6,-2.1,.2,'yellow',MET)
    b.tile(1.6,.7,.4,1.7,.9,2.4,'red'); [b.add(CYL,x,.2,z,1.1,1.1,.16,'yellow',5) for x in(1.5,3.4) for z in(.7,2.5)]; b.cyl(2.45,1.6,1.2,.45,.9,'yellow',MET); b.tile(-3.5,y+3.2*H,2.95,4.8,.6,.12,'cream')
@tpl('uk_old_park')
def _(b): # formal garden
    b.slab(-4,0,-4,8,8,'green',.2,studs=True); b.slab(-.6,.2,-3.9,1.2,7.8,'stone',.12,n=1.95); b.slab(-3.9,.2,-.6,7.8,1.2,'stone',.12,n=1.95); b.cyl(0,.2,0,1.6,.45,'stone'); b.cyl(0,.6,0,1.35,.1,'water',WAT); b.cyl(0,.6,0,.3,1.2,'stone'); b.cyl(0,1.8,0,.8,.2,'stone'); b.cyl(0,2,0,.12,.8,'water',WAT)
    for sx in(-1,1):
        for sz in(-1,1):
            [b.tile(sx*1+(q*.9 if sx>0 else -q*.9-.8),.2,sz*3.4-.2,.8,.7,.4,'dgreen') for q in range(3)]; b.cone(sx*3.3,.2,sz*3.2,.5,2,'dgreen'); [b.flower(sx*(1.3+(q%3)*.6),sz*(1.4+(q//3)*.6),('red','pink','yellow')[(q+sx)%3],.2) for q in range(6)]
@tpl('uk_old_water')
def _(b): # brick pumping house
    b.slab(-3.6,0,-3.6,7.2,7.2,'stone',.2); y=.2; b.walls(-2.6,y,-2.8,5.2,4.8,4,RB,{'f':[(1,.9,1,3,'w'),(2.2,1,0,2,'d'),(3.4,.9,1,3,'w')],'l':[(1.8,1,1,3,'w')],'r':[(1.8,1,1,3,'w')]},'cream','dgreen'); b.slab(-2.8,y+4*H,-3,5.6,5.2,'cream',.35,n=2.8); b.gable(-2.8,y+4*H+.35,-3,5.6,5,['sblue','dgray'],'lbrick','x'); [b.cyl(2,y+4*H+i*1.2,-2,.5-.03*i,1.2,'lbrick') for i in range(5)]; b.cyl(-2.4,.2,2.9,.3,1.4,'dgreen'); b.tile(-2.5,1.3,3.1,.2,.2,.6,'dgreen'); b.tile(-3.1,.2,3.1,1.4,.5,.5,'stone')
# ---- new ----
@tpl('uk_new_home1a')
def _(b): # semi-detached pair
    b.slab(-3.9,0,-3.9,7.8,7.8,'green',.2,studs=True,n=3.9); y=.2; w=[(2.7,1,3.6,5,'w'),(4.1,1,3.6,5,'w')]; w=[(2.7,.9,4,5,'w'),(4.2,.9,4,5,'w')]
    b.walls(-3.9,y,-3.6,7.8,5,3,RB,{'f':[(2.7,1,0,2,'d'),(4.1,1,0,2,'d')],'b':[(1,1.4,1,2,'w'),(5.4,1.4,1,2,'w')],'l':[(2,1,1,2,'w')],'r':[(2,1,1,2,'w')]},'white','blue'); b.walls(-3.9,y+3*H,-3.6,7.8,5,3,['cream','white','cream'],{'f':[(2.7,.9,1,2,'w'),(4.2,.9,1,2,'w')],'b':[(1,1.4,1,2,'w'),(5.4,1.4,1,2,'w')]},'white')
    for x in(-3.6,1.4): b.add(SLOPE,x+1.1,bay(b,x,y,1.4,2,'lbrick'),2,2.3,.9,1.3,'dorange',0)
    b.gable(-4,y+6*H,-4,8,6,['dorange','brown','dorange'],'lbrick','x'); chimney(b,-.5,y+6*H+1.4,-1.4,3); [b.tile(x,.2,3.5,2.5,.8,.4,'dgreen') for x in(-3.8,1.3)]; b.tile(-.9,.2,1.6,1.8,.07,2.2,'stone'); b.tile(2.6,.27,2.5,1.1,.5,.9,'azure') if False else None
@tpl('uk_new_home1b')
def _(b): # new-build detached house
    b.slab(-3.9,0,-3.9,7.8,7.8,'green',.2,studs=True,n=3.9); y=.2; b.walls(-3.7,y,-3.4,5,5,5,YB,{'f':[(.7,1.4,1,2,'w'),(3,1,0,2,'d'),(.7,1.4,3,4,'w'),(3,1,3,4,'w')],'l':[(2,1,1,2,'w'),(2,1,3,4,'w')],'b':[(1,1.4,1,2,'w'),(1,1.4,3,4,'w')]},'white','dgray'); b.gable(-4,y+5*H,-3.7,5.6,5.6,['dgray','sblue','dgray'],'tan','x'); b.walls(1.3,y,-3.2,2.5,4.6,2,YB,{'f':[(.35,1.8,0,2,'G')]},'white','white'); b.gable(1.2,y+2*H,-3.4,2.8,5.2,['dgray','sblue'],'tan','z')
    b.tile(1.4,.2,1.4,2.4,.06,2.5,'lgray'); b.tile(1.7,.5,1.9,1.5,.5,1.9,'azure'); b.tile(1.8,1,2.2,1.3,.4,1.1,'black'); [b.add(CYL,x,.2,z,.5,.5,.2,'black',5) for x in(1.75,3.15) for z in(2.3,3.4)]; b.tile(-.8,.2,1.6,1,.06,2.3,'stone'); b.add(SLOPE,-.2,y+2.6,2.1,1.5,.6,1,'dgray',0); b.tree(-3,2.8,.5,.2); [b.tile(-3.4+q*.7,y+5*H+1.25+q*0,1.05,.6,.1,.1,'dblue') for q in range(0)]
@tpl('uk_new_home2a')
def _(b): # London terrace, three storeys
    b.slab(-3.9,0,-3.9,7.8,7.8,'stone',.2); y=.2
    for x0,c,d in((-3.9,YB,'dblue'),(0,YB,'red')):
        w=[(.6,1,c0,c0+2,'w') for c0 in(4,7)]+[(2.3,1,c0,c0+2,'w') for c0 in(4,7)]; b.walls(x0,y,-3.6,3.9,5.4,9,c,{'f':w+[(2.5,1,0,2,'d')],'b':w},'white',d); b.tile(x0,y,1.7,3.9,.02+3.4,.2,'white'); b.tile(x0+2.5,y,1.86,1,2.4,.12,d); bay(b,x0+.2,y,1.8,1,'white',2); b.tile(x0-.02,y+9*H,-3.7,3.94,.5,5.7,'white'); b.tile(x0+1.9,y+9*H+.5,1.2,.1,.7,.7,'tan')
    b.gable(-3.9,y+9*H+.5,-3.5,7.8,4,['sblue','dgray'],'tan','x'); chimney(b,-3.8,y+9*H+.5,-1.6,3); chimney(b,-.5,y+9*H+1,-1.6,3); chimney(b,2.8,y+9*H+.5,-1.6,3); rail(b,-3.8,3.7,2.3); rail(b,.1,3.7,2.3); b.tree(-1.1,3.4,.36,.2) if False else None
@tpl('uk_new_home2b')
def _(b): # yellow-brick flats with corner balconies
    b.slab(-3.9,0,-3.9,7.8,7.8,'lgray',.2); y=.2
    for k in range(5):
        c=YB if k<4 else ['dgray','sblue']; o=[(.8,1.6,0,2,'g'),(3.1,1.2,0,2,'w')]; b.walls(-3.6,y,-3.6,6.8,6.2,2,c,{'f':o if k else [(1,2,0,2,'g'),(3.6,1,0,2,'d')],'b':[(1,1.4,0,2,'w'),(4,1.4,0,2,'w')],'l':[(1.6,1.4,0,2,'w'),(3.8,1.4,0,2,'w')],'r':[(1.2,1.4,0,2,'w')]},'dgray','azure'); b.slab(-3.7,y+2*H,-3.7,7,6.4,'stone',.22,n=3.5)
        if k: b.tile(1.2,y-.2,1.4,2.7,.2,2.3,'lgray'); b.tile(1.2,y,3.6,2.7,.95,.1,'dgray'); b.tile(3.8,y,1.4,.1,.95,2.3,'dgray'); b.tile(1.7,y,2.55,1.3,2,.12,'glass',WIN)
        y+=2*H+.22
    [b.tile(x,y,z,1.8,.14,1.1,'dblue') for x in(-3,-.8) for z in(-2.8,-1.2)]; b.tree(-3.1,3.3,.5); b.tile(-.4,.2,3,1.4,.6,.6,'dorange')
@tpl('uk_new_home3a')
def _(b): # council tower with coloured panels
    b.slab(-4,0,-4,8,8,'lgray',.2); y=.2; b.tile(-3.2,y,-3.2,6.4,2.6,6.2,'dgray'); b.tile(-1,y,2.95,2,2.2,.12,'glass',WIN); b.tile(-1.6,y+2.3,2.9,3.2,.25,1,'red'); y+=2.6
    for k in range(11):
        b.slab(-3.6,y,-3.5,7.2,6.8,'stone',.3,n=3.6); y+=.3; b.tile(-3.4,y,-3.3,6.8,2,6.4,'stone' if k%2 else 'cream')
        for z,s in((3.02,1),(-3.42,-1)):
            for q in range(4): x=-3.25+q*1.64; (b.tile(x,y+.75,z,1.5,1.1,.12,'glass',WIN),b.tile(x,y,z,1.5,.7,.14,('azure','yellow','red')[k//4] if q in(0,3) else 'white'))
        for x in(-3.45,3.32): [b.tile(x,y+.75,-2.6+q*1.9,.13,1.1,1.3,'glass',WIN) for q in range(3)]
        y+=2
    b.slab(-3.7,y,-3.6,7.4,7,'lgray',.35,n=3.7); b.box(-1.4,y+.35,-1.6,2.8,1.2,2.8,'dgray'); [b.cyl(x,y+.35,-2.6,.07,2.6,'black') for x in(-2.6,2.4)]; b.tree(-3.3,3.6,.5); b.tree(3.3,3.6,.5)
@tpl('uk_new_home3b')
def _(b): # riverside flats with curved glass front
    b.slab(-4,0,-4,8,8,'stone',.2); y=.2
    for k in range(9):
        b.slab(-3.6,y,-3.7,7.2,4.6,'white',.3,n=3.6); b.cyl(0,y,.6,3.55,.3,'white'); y+=.3; b.tile(-3.4,y,-3.5,6.8,2.1,4.2,'dblue'); b.cyl(0,y,.5,3.05,2.1,'glass',WIN); [b.tile(-3.4+q*1.72,y,-3.6,1.6,2.1,.12,'glass',WIN) for q in range(4)]
        for q in range(9): a=.25+q*.33; b.tile(3.4*math.cos(a)-.05,y,.6+3.4*math.sin(a)-.05,.1,.8,.1,'steel',MET)
        for x in(-3.55,3.4): [b.tile(x,y+.2,-3.1+q*1.7,.15,1.7,1.2,'glass',WIN) for q in range(2)]
        y+=2.1
    b.slab(-3.7,y,-3.8,7.4,4.8,'white',.35,n=3.7); b.cyl(0,y,.6,3.6,.35,'white'); b.cyl(0,y+.35,.2,2.1,1.9,'glass',WIN); b.cyl(0,y+2.25,.2,2.4,.3,'white'); b.tree(-3.4,3.5,.45); b.tree(3.4,3.5,.45,0,'lime')
@tpl('uk_new_shop')
def _(b): # high street parade
    b.slab(-4,0,-4,8,8,'stone',.2); y=.2
    for i,(c,s) in enumerate((('blue','white'),('dgreen','yellow'),('dred','cream'))):
        x=-3.9+i*2.6; b.tile(x+.05,y,-3.4,2.5,3.2,4.6,'dgray'); b.tile(x+.2,y+.4,1.15,1.35,2,.12,'glass',WIN); b.tile(x+1.7,y,1.15,.7,2.4,.12,'glass',WIN); b.tile(x,y,1.1,.16,3.2,.35,c); b.tile(x+2.44,y,1.1,.16,3.2,.35,c); b.tile(x,y+2.5,1.1,2.6,.75,.4,c); [b.tile(x+.4+q*.45,y+2.72,1.5,.28,.34,.06,s) for q in range(4)]
        [b.add(SLOPE,x+.3+q*.5,y+1.95,2,.5,.55,1.1,c if q%2==0 else 'white',0) for q in range(5)] if i==1 else None
    b.walls(-3.9,y+3.3,-3.5,7.8,4.8,5,RB,{'f':[(.8,1,1,3,'w'),(3.3,1,1,3,'w'),(5.9,1,1,3,'w')],'b':[(.8,1,1,3,'w'),(3.3,1,1,3,'w'),(5.9,1,1,3,'w')]},'white'); b.slab(-4,y+3.3+5*H,-3.7,8,5.2,'white',.35,n=4); b.gable(-3.9,y+3.65+5*H,-3.6,7.8,5,['sblue','dgray'],'lbrick','x'); chimney(b,-.5,y+4.6+5*H,-1.6,2.6); phonebox(b,2.6,2.7); postbox(b,1.5,3.2); b.tile(-3.4,.2,3,1.6,.5,.5,'dorange')
@tpl('uk_new_work',2)
def _(b): # engineering works with north-light roof
    b.slab(-7.7,0,-7.7,15.4,15.4,'dgray',.2,n=3.85); y=.2
    b.walls(-7.3,y,-7.3,14.6,9,4,RB,{'f':[(1,3,0,3,'G'),(5.4,3,0,3,'G'),(10,1,0,2,'d'),(11.8,1.6,1,2,'w')],'l':[(1,2,2,3,'w'),(5,2,2,3,'w')],'r':[(1,2,2,3,'w'),(5,2,2,3,'w')]},'white','dblue')
    for k in range(5): # brick gables make the saw teeth
        x=-7.3+k*2.92; [b.tile(x+(q*.7),y+4*H,1.0-.35,2.92-q*.7,.6*(1)+q*0,.7,'lbrick') for q in range(0)]; b.add(SLOPE,x+1.46,y+4*H,-2.9,2.9,2.6,8.4,'sblue',3); b.tile(x+2.8,y+4*H+.3,-6.9,.14,2.1,8,'glass',WIN); b.add(SLOPE,x+1.46,y+4*H,1.35,2.9,2.7,.6,'lbrick',3)
    b.cyl(6.2,y,4.6,1.1,1,'stone'); [b.cyl(6.2,y+1+i*1.5,4.6,1-.035*i,1.5,'lbrick') for i in range(11)]; b.cyl(6.2,y+17.5,4.6,.75,.4,'dgray')
    for k in range(4): b.box(-7+k*2.2,.2,3.2+(k%2)*1.6,1.8,.9,1.2,('orange','lgray','azure','yellow')[k]); b.box(-6.8+k*2.2,1.1,3.2+(k%2)*1.6,1.4,.9,1.2,('lgray','azure','yellow','orange')[k])
    b.tile(2.4,.2,3,1.9,1.8,3.8,'white'); b.tile(2.45,.2,6.7,1.8,1.2,.8,'white'); b.tile(2.5,1,7.46,1.7,.6,.08,'glass',WIN); [b.add(CYL,x,.2,z,.6,.6,.2,'black',5) for x in(2.4,4.3) for z in(3.8,6.7)]; b.tile(-3,y+3.1*H,1.72,5.4,.8,.12,'dblue')
@tpl('uk_new_workb',2)
def _(b): # car plant with wind-shaped roof
    b.slab(-7.7,0,-7.7,15.4,15.4,'lgray',.2,n=3.85); y=.2; b.tile(-7.2,y,-7.2,14.4,4.6,9,'dgray'); [b.tile(-7.1+k*1.8,y+.3,1.75,1.66,3.2,.14,'glass',WIN) for k in range(8)]; [b.tile(-7.2,y+4.6+i*.42,-7.2+.9*i*.5,14.4,.42,9-.9*i,('white','lgray')[i%2]) for i in range(5)]; b.tile(-7.4,y+4.1,1.7,14.8,.6,.8,'white'); b.tile(-3,y+3.1,1.9,6,.9,.12,'dred')
    [b.tile(-6.6+k*3.4,y+6.7,-5.6,2.4,.14,5,'dblue') for k in range(4)]; b.cyl(4.6,y,-6.6,.14,13,'white'); [b.tile(*q,'white') for q in((4.5,13.1,-6.4,.22,2.8,.12),(4.6,13,-6.4,2.4,.22,.12),(2.2,12.7,-6.4,2.4,.22,.12))]
    for i in range(5):
        for j in range(2): x=-7+i*2.5; z=3.4+j*2.4; c=('dred','lgray','dblue','white','dgreen')[(i+j*2)%5]; b.tile(x,.36,z,2,.45,1.1,c); b.tile(x+.4,.8,z+.08,1.05,.4,.94,'black'); b.tile(x+.5,1.18,z+.12,.85,.1,.86,c); [b.tile(x+q,.2,z-.04,.38,.36,1.18,'black') for q in(.25,1.4)]
    b.tree(6.6,6.4,.6)
@tpl('uk_new_tavern')
def _(b): # corner pub with beer garden
    b.slab(-4,0,-4,8,8,'stone',.2); y=.2; b.walls(-3.7,y,-3.7,6.2,5.6,3,'dblue',{'f':[(.7,1.6,1,2.4,'w'),(2.7,1,0,2,'d'),(4,1.6,1,2.4,'w')],'l':[(2,1.6,1,2,'w')],'r':[(2,1.6,1,2,'w')]},'cream','dred'); b.tile(-3.85,y+3*H-.65,1.85,6.5,.75,.3,'black'); [b.tile(-2.8+q*.6,y+3*H-.48,2.12,.36,.4,.06,'yellow',MET) for q in range(8)]; b.walls(-3.7,y+3*H,-3.7,6.2,5.6,3,YB,{'f':[(.8,1,1,2,'w'),(2.7,1,1,2,'w'),(4.6,1,1,2,'w')],'b':[(1,1,1,2,'w'),(4,1,1,2,'w')]},'white'); b.slab(-3.9,y+6*H,-3.9,6.6,6.1,'white',.35,n=3.3); b.gable(-3.7,y+6*H+.35,-3.7,6.2,5.6,['sblue','dgray'],'tan','x'); chimney(b,-3.4,y+6*H+1.2,-1.4,2.8)
    [b.ball(x,y+3*H+.35,2.25,.34,c) for x,c in((-3.2,'pink'),(-1.6,'red'),(.2,'pink'),(1.8,'yellow'))]; b.tile(2.6,4.6,2,.14,.14,1.2,'black'); b.tile(2.56,3.1,2.2,.22,1.4,.9,'dblue'); b.tile(2.53,3.4,2.35,.28,.8,.55,'yellow',MET)
    for x,z in((-2.6,3.2),(.2,3.2)): b.tile(x-.9,.75,z-.4,1.8,.12,.8,'dorange'); b.tile(x-.9,.5,z-.75,1.8,.1,.25,'dorange'); b.tile(x-.9,.5,z+.5,1.8,.1,.25,'dorange'); b.tile(x-.08,.2,z-.6,.16,.6,1.2,'brown')
    b.cyl(3.1,.2,-.6,.09,2.6,'white'); b.cone(3.1,2.6,-.6,.85,.6,'red'); b.cyl(3.1,.2,-.6,.4,.7,'dorange'); b.tree(3.1,-3,.5)
@tpl('uk_new_school',2)
def _(b): # red-brick primary school
    b.slab(-7.7,0,-7.7,15.4,15.4,'green',.2,studs=True,n=3.85); y=.2; w=[(1,2,1,2,'w'),(4,2,1,2,'w'),(8.4,2,1,2,'w'),(11.4,2,1,2,'w')]
    b.walls(-7.2,y,-7,14.4,6,4,RB,{'f':w+[(6.6,1.2,0,2,'d')],'b':w,'l':[(2,2,1,2,'w')],'r':[(2,2,1,2,'w')]},'white','blue'); b.gable(-7.5,y+4*H,-7.3,15,6.8,['sblue','dgray','sblue'],'lbrick','x'); b.walls(-1.7,y+4*H,-2.6,3.4,2,3,RB,{'f':[(1.2,1,0,2,'w')]},'white'); b.gable(-2,y+7*H,-2.8,4,2.6,['sblue','dgray'],'lbrick','z'); b.tile(-.7,y+4*H+4.6,-3.2,1.4,1.4,1.4,'white'); b.cone(0,y+4*H+6,-2.5,1.1,1.4,'sgreen')
    b.tile(-7,.2,.2,14,.24,6.8,'dgray'); [b.tile(-6.4+k*.8,.43,1+(.8 if k in(2,5) else 0),.7,.03,.7,('red','yellow','azure','white')[k%4]) for k in range(8)]; b.cyl(3.8,.43,3.6,1.5,.03,'yellow'); b.cyl(3.8,.44,3.6,1.3,.035,'dgray'); b.cyl(3.8,.45,3.6,.5,.04,'red')
    [b.tile(x,.4,z,.14,2.2,.14,'azure') for x in(-6,-4.6) for z in(4,5.4)]; b.slab(-6,2.6,4,1.54,1.54,'red',.2); b.add(SLOPE,-3.6,.4,4.75,2,2.1,.9,'yellow',1); b.tile(-7.5,.2,7.2,6,1.2,.16,'dgreen'); b.tile(1.5,.2,7.2,6,1.2,.16,'dgreen'); [b.tile(6.2,.2+.5*q,-.2+q*0,.1,.5,.1,'white') for q in range(0)]; b.tree(6.2,5.6,.8,.4)
@tpl('uk_new_landmark',2)
def _(b): # tapering glass spire
    b.slab(-7.7,0,-7.7,15.4,15.4,'stone',.3,n=3.85); y=.3; n=30
    for k in range(n):
        t=k/n; w=11.6*(1-t)**.92+.9; b.slab(-w/2,y,-w/2,w,w,'white',.16,n=max(1,w/2)); y+=.16; h=1.65; b.tile(-w/2+.12,y,-w/2+.12,w-.24,h,w-.24,'glass',WIN)
        for s in(-1,1):
            for q in(-1,1): b.tile(s*(w/2-.05)-.16,y,q*(w/2-.05)-.16,.32,h,.32,'white')
        y+=h
    for a,c in((-.45,.3),(.3,-.35),(-.1,.5)): b.tile(a-.1,y,c-.1,.22,3.6+a*2,.22,'steel',MET)
    b.ball(0,y+3.2,0,.2,'red',LAMP); b.tile(-3,.3,5.6,6,.3,1.9,'white') if False else None; b.tile(-2.4,3,5.9,4.8,.25,1.6,'white'); [b.cyl(x,.3,7.2,.12,2.7,'steel',MET) for x in(-2.2,2.2)]; [b.tree(x,z,.7,.3,c) for x,z,c in((-6.8,6.8,'green'),(6.8,6.8,'lime'),(6.8,-6.8,'green'),(-6.8,-6.8,'lime'))]; phonebox(b,4.6,6.4,.3)
@tpl('uk_new_wonder',2)
def _(b): # great observation wheel by the river
    b.slab(-7.7,0,-7.7,15.4,15.4,'stone',.3,n=3.85); b.tile(-7.7,.25,3.4,15.4,.16,4.2,'water',WAT); b.slab(-7.7,.1,2.9,15.4,.5,'lgray',.7,n=3.85); R=10; cy=12
    for s in(-1,1):
        for i in range(12): t=i/11; b.tile(s*4.4*(1-t)-.3,.3+i*1.0,-6.4+4.6*t-.3,.6,1.05,.6,'white')
    b.add(CYL,0,cy-.6,-1.2,1.2,1.2,3.4,'white',4); b.spinner(0,cy,.6,'uk_new_wheel')
    b.tile(-2.4,.3,1.2,4.8,1,1.5,'lgray'); b.tile(-2.4,1.3,1.2,4.8,.1,1.5,'white'); b.walls(-7,.3,-2.6,3.6,3,2,'white',{'f':[(1,1.6,0,2,'g')]},'azure'); b.slab(-7.2,.3+2*H,-2.8,4,3.4,'azure',.3,n=2); [b.tree(x,z,.75,.3,c) for x,z,c in((-6.6,-6.4,'green'),(6.6,-6.4,'lime'),(6.4,-1,'green'))]; b.tile(3,.4,4.6,3.6,.6,1.6,'white'); b.tile(3.3,1,4.8,2.4,.7,1.2,'glass',WAT); b.tile(3.2,1.7,4.7,2.7,.14,1.4,'red'); b.tile(3,.36,4.55,3.6,.16,1.7,'red')
@tpl('uk_new_wheel')
def _(b): # spins about z
    R=10; n=32
    for k in range(n):
        a=2*math.pi*k/n; c,s=math.cos(a),math.sin(a); [b.tile(c*r-.55,s*r-.55,z,1.1,1.1,.22,'white') for r in(R-.5,) for z in(-.7,.5)]
        if k%2==0: b.tile(c*(R+.55)-.5,s*(R+.55)-.5,-.75,1,1,1.5,'glass',WAT); b.tile(c*(R+.55)-.52,s*(R+.55)-.1,-.78,1.04,.2,1.56,'steel',MET)
        if k%4==0:
            for q in range(12): r=.8+q*.73; b.tile(c*r-.06,s*r-.06,-.06,.12,.12,.12,'steel',MET)
    b.add(CYL,0,-.9,0,1.8,1.8,1.4,'lgray',4)
@tpl('uk_new_park')
def _(b): # playground square
    b.slab(-4,0,-4,8,8,'green',.2,studs=True); b.tile(-3.6,.2,-3.6,4.6,.24,4.6,'dorange'); [b.tile(x,.4,-2.6,.16,2.6,.16,'blue') for x in(-3.3,-.6)]; b.tile(-3.3,2.9,-2.6,2.86,.16,.16,'blue'); [(b.tile(x,.9,-2.55,.05,2,.05,'black'),b.tile(x+.5,.9,-2.55,.05,2,.05,'black'),b.tile(x-.05,.85,-2.75,.65,.1,.45,'yellow')) for x in(-2.9,-1.7)]; b.add(SLOPE,-1.2,.44,-.6,2,1.8,.8,'red',3); b.tile(-.3,.44,-1,.9,1.9,.8,'azure')
    rail(b,-3.9,3.8,3); rail(b,1.2,3.8,2.7); b.tree(2.6,-2.6,1,.2); b.tree(2.8,1.6,.75,.2,'lime'); b.tile(-3,.2,2.2,1.6,.5,.45,'brown'); [b.flower(-.6+q*.4,2.4,('red','yellow')[q%2],.2) for q in range(5)]
X.people(tpl,'uk','top','flat'); tpl('uk_new_van')(X.cab); tpl('uk_new_bus')(X.doubledecker)

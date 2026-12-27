"""Street life: things that stand in the street, riders and festival pieces. No part of the simulation.
pave_*: at most .7 deep, stands on the pavement, front to the road (+z). lot_*: about 3.6 x 2.8, stands on free grass, front +z."""
import math
from kit import *
from town import tpl
def legs(b,x0,z0,w,d,h,c='brown',y=0):
    for x in(x0,x0+w-.12):
        for z in(z0,z0+d-.12): b.tile(x,y,z,.12,h,.12,c)
def table(b,x,z,w,d,h=.8,c='brown'): legs(b,x-w/2,z-d/2,w,d,h,c); b.tile(x-w/2,h,z-d/2,w,.12,d,c)
def heap(b,x,y,z,c,r=.16,n=5):
    for i in range(n): b.ball(x+(.0 if i==0 else math.cos(i*1.57)*r*1.15),y+r*(1.9 if i==0 else 1),z+(0 if i==0 else math.sin(i*1.57)*r*1.15),r,c)
def awning(b,x0,y,z0,w,d,cs,h=.16,drop=True):
    n=round(w/.45)
    for i in range(n):
        c=cs[i%len(cs)]; m=PAINT if c=='paint' else PLA; b.tile(x0+i*w/n,y,z0,w/n,h,d,c,m)
        if drop: b.tile(x0+i*w/n,y-.3,z0+d-.1,w/n,.32,.1,c,m)
def posts(b,x0,z0,w,d,h,c='brown'): legs(b,x0,z0,w,d,h,c)
def crate(b,x,z,c,y=0,w=.8,wood='tan'): b.tile(x-w/2,y,z-.28,w,.45,.56,wood); b.tile(x-w/2+.08,y+.4,z-.2,w-.16,.12,.4,c)
def stall(b,cs,goods,wood='brown',h=2.75):
    posts(b,-1.7,-1.1,3.4,2.0,h,wood); b.tile(-1.55,0,.05,3.1,.95,.8,wood); b.tile(-1.65,.95,0,3.3,.12,.95,'tan'); awning(b,-1.85,h,-1.25,3.7,2.7,cs)
    for i,g in enumerate(goods): x=-1.25+i*2.5/(len(goods)-1); b.tile(x-.32,1.07,.14,.64,.14,.66,'tan'); heap(b,x,1.2,.47,g,.15)
def wheel(b,x,z,r,c='dorange',y=0,t=.14): b.add(CYL,x,y,z,2*r,2*r,t,c,5); b.add(CYL,x,y+r*.72,z,r*.55,r*.55,t+.1,'dbrown',5)
def parasol(b,x,z,h=2.6,r=1.3,c='paint',c2='white'):
    b.cyl(x,0,z,.28,.14,'dgray'); b.cyl(x,.1,z,.06,h,'white'); b.cyl(x,h-.1,z,r,.12,c,PAINT if c=='paint' else PLA); b.cone(x,h+.02,z,r*.92,.5,c2); b.cone(x,h+.2,z,r*.62,.42,c,PAINT if c=='paint' else PLA)
def bench(b,c='brown',leg='black',w=2.2):
    for x in(-w/2+.1,w/2-.25): b.tile(x,0,-.3,.15,.5,.5,leg); b.tile(x,.5,-.34,.15,.6,.1,leg)
    for z in(-.26,-.02): b.tile(-w/2,.5,z,w,.1,.2,c)
    for y in(.72,.98): b.tile(-w/2,y,-.36,w,.18,.09,c)
def shelter(b,frame,roof,sign):
    for x in(-1.4,1.3): b.tile(x,0,-.32,.1,2.5,.1,frame); b.tile(x,0,.2,.1,2.5,.1,frame)
    b.tile(-1.3,.3,-.3,2.6,1.9,.06,'glass',WAT); b.tile(-1.55,2.5,-.42,3.1,.16,.84,roof); b.tile(-.9,.5,-.22,1.8,.1,.34,'tan'); b.tile(1.42,.5,-.3,.08,1.5,.5,sign); b.tile(-1.55,2.66,.3,.7,.3,.08,sign)
def barrel(b,x,z,c='brown',h=.95): b.cyl(x,0,z,.3,h,c); b.cyl(x,.2,z,.32,.07,'dgray'); b.cyl(x,.68,z,.32,.07,'dgray')
def fire(b,x,y,z,k=1): b.cone(x,y,z,.42*k,.9*k,'orange',LAMP); b.cone(x+.16*k,y,z+.1*k,.24*k,.6*k,'yellow',LAMP); b.cone(x-.18*k,y,z-.1*k,.22*k,.5*k,'red',LAMP)

# ---- everywhere ----
@tpl('life_new_pave_cafe')
def _(b):
    for x in(-.75,.75): b.cyl(x,0,0,.2,.06,'black'); b.cyl(x,0,0,.05,.8,'black'); b.cyl(x,.8,0,.34,.08,'white'); b.cyl(x+.1,.88,.08,.07,.12,'cream')
    for x in(-1.25,-.2,.25,1.28): b.cyl(x,0,0,.17,.45,'paint',PAINT); b.cyl(x,.45,0,.21,.07,'black')
@tpl('life_new_bike')
def _(b):
    for z in(-.62,.62): b.add(CYL,0,0,z,.82,.82,.07,'black',5); b.add(CYL,0,.29,z,.24,.24,.12,'steel',5,MET)
    b.tile(-.05,.62,-.5,.1,.1,1.0,'paint',PAINT); b.tile(-.05,.3,-.12,.1,.4,.12,'paint',PAINT); b.tile(-.05,.4,.5,.1,.75,.1,'paint',PAINT); b.tile(-.32,1.12,.42,.64,.08,.08,'black'); b.tile(-.1,.85,-.4,.2,.1,.32,'black')
    b.cyl(-.13,.4,-.05,.11,.55,'dblue'); b.cyl(.13,.55,-.02,.11,.42,'dblue'); b.cone(0,.93,-.18,.34,.86,'paint',PAINT); b.ball(0,2.0,-.12,.25,'nougat'); b.ball(0,2.1,-.14,.27,'white'); b.tile(-.34,1.3,0,.1,.1,.5,'nougat'); b.tile(.24,1.3,0,.1,.1,.5,'nougat')
def beast(b,c,mane,y=.85,ln=1.7):
    for x in(-.24,.24):
        for z in(-ln/2+.15,ln/2-.2): b.cyl(x,0,z,.1,y,c); b.cyl(x,0,z,.12,.14,'black')
    b.tile(-.38,y-.1,-ln/2,.76,.72,ln,c); b.tile(-.17,y+.35,ln/2-.18,.34,.85,.4,c); b.tile(-.17,y+.95,ln/2-.12,.34,.36,.78,c); b.tile(-.06,y+.5,ln/2-.3,.12,.85,.16,mane); b.tile(-.07,y-.15,-ln/2-.14,.14,.65,.16,mane)
    for x in(-.12,.12): b.cone(x,y+1.28,ln/2+.02,.07,.2,c)
def rider(b,y,hat):
    for x in(-.42,.42): b.tile(x-.09,y-.6,-.12,.18,.7,.26,'dblue')
    b.cone(0,y,-.05,.36,.95,'paint',PAINT); b.ball(0,y+1.12,-.05,.26,'nougat')
    if hat=='cowboy': b.cyl(0,y+1.24,-.05,.48,.07,'brown'); b.cyl(0,y+1.3,-.05,.26,.27,'brown')
    if hat=='top': b.cyl(0,y+1.24,-.05,.4,.06,'black'); b.cyl(0,y+1.29,-.05,.25,.42,'black')
    if hat=='doppi': b.tile(-.24,y+1.28,-.29,.48,.22,.48,'black'); b.tile(-.25,y+1.34,-.15,.5,.09,.2,'white')

# ---- Uzbek, old ----
@tpl('life_uz_old_lot_spice')
def _(b): stall(b,('dred','cream','turq','cream'),('dorange','yellow','dred','olive','tan'))
@tpl('life_uz_old_lot_tapchan')
def _(b):
    legs(b,-1.7,-1.25,3.4,2.5,.6,'dbrown'); b.tile(-1.75,.6,-1.3,3.5,.16,2.6,'brown'); b.tile(-1.55,.76,-1.1,3.1,.1,2.3,'dred'); b.tile(-1.3,.86,-.85,2.6,.03,1.8,'cream'); b.tile(-1.1,.88,-.65,2.2,.03,1.4,'dred')
    b.tile(-1.75,.76,-1.3,3.5,.6,.14,'brown'); b.tile(-1.75,.76,-1.3,.14,.6,2.2,'brown'); b.tile(1.61,.76,-1.3,.14,.6,2.2,'brown'); b.tile(-.5,.9,-.4,1,.32,.8,'brown'); b.cyl(0,1.22,0,.16,.24,'turq'); b.ball(0,1.52,0,.09,'white'); b.cyl(.32,1.22,.12,.1,.1,'white'); b.cyl(-.32,1.22,-.1,.1,.1,'white'); b.cyl(-.25,1.22,.25,.16,.06,'dorange')
@tpl('life_uz_old_lot_potter')
def _(b):
    posts(b,-1.7,-1.2,3.4,1.4,2.3,'dbrown'); b.tile(-1.85,2.3,-1.35,3.7,.16,1.9,'straw')
    for i,(x,z,r,h,c) in enumerate(((-1.3,.7,.32,.7,'dorange'),(-.5,.9,.26,.5,'turq'),(.2,.75,.36,.85,'lbrick'),(1.0,.9,.24,.45,'azure'),(1.45,.5,.3,.6,'dorange'),(-1.2,-.5,.4,1.0,'lbrick'),(1.1,-.6,.42,1.1,'dorange'))): b.cyl(x,0,z,r*.7,h*.3,c); b.cyl(x,h*.25,z,r,h*.5,c); b.cyl(x,h*.7,z,r*.55,h*.3,c)
    b.cyl(-.1,0,-.5,.4,.6,'brown'); b.cyl(-.1,.6,-.5,.5,.1,'stone'); b.cyl(-.1,.7,-.5,.2,.4,'lbrick')
@tpl('life_uz_old_pave_carpets')
def _(b):
    b.cyl(-1.4,0,0,.07,2.2,'dbrown'); b.cyl(1.4,0,0,.07,2.2,'dbrown'); b.tile(-1.5,2.1,-.06,3,.12,.12,'dbrown')
    for x,c,d in((-.95,'dred','cream'),(0,'dblue','orange'),(.95,'dorange','turq')): b.tile(x-.42,.5,-.03,.84,1.62,.08,c); b.tile(x-.28,.72,.04,.56,1.2,.03,d); b.tile(x-.18,.9,.06,.36,.84,.03,c); b.tile(x-.42,.4,-.02,.84,.1,.06,'cream')
@tpl('life_uz_old_pave_samovar')
def _(b):
    table(b,0,0,1.7,.6,.75); b.cyl(-.35,.87,0,.2,.12,'yellow',MET); b.cyl(-.35,.98,0,.26,.42,'yellow',MET); b.cone(-.35,1.4,0,.2,.2,'yellow',MET); b.ball(-.35,1.66,0,.07,'yellow',MET); b.cyl(.25,.87,.08,.13,.18,'azure')
    for x in(.52,.7): b.cyl(x,.87,-.08,.08,.09,'white')
    b.cyl(1.2,0,0,.24,.45,'dred')
@tpl('life_uz_old_rider')
def _(b):
    beast(b,'dtan','brown',1.15,1.7); b.ball(0,2.0,-.3,.36,'dtan'); b.tile(-.62,1.2,-.55,.26,.6,.8,'dred'); b.tile(.36,1.2,-.55,.26,.6,.8,'turq'); b.tile(-.42,1.72,-.1,.84,.1,.6,'cream'); rider(b,1.85,'doppi')
# ---- Uzbek, modern ----
@tpl('life_uz_new_lot_melons')
def _(b):
    parasol(b,0,-.3,2.7,1.6,'paint'); b.tile(-1.7,0,.1,3.4,.5,.9,'tan'); b.tile(-1.6,.5,-.35,3.2,.5,.5,'tan')
    for i in range(5): b.ball(-1.3+i*.65,.78,.55,.29,('green','yellow','dgreen','yellow','green')[i]); b.ball(-1.2+i*.6,1.22,-.1,.22,('red','orange','red','lime','orange')[i])
@tpl('life_uz_new_lot_plov')
def _(b):
    awning(b,-1.8,2.8,-1.3,3.6,2.4,('azure','white')); posts(b,-1.7,-1.2,3.4,2.1,2.8,'steel')
    for i in range(6): b.box(-.95+.0+.8*math.cos(i*1.047)+.65,0,.65*math.sin(i*1.047)-.45,.42,.6,.42,'lbrick')
    fire(b,-.1,.05,-.25,.5); b.cyl(-.1,.55,-.25,.72,.16,'black',MET); b.cyl(-.1,.7,-.25,.92,.32,'black',MET); b.cyl(-.1,.96,-.25,.82,.1,'orange'); b.ball(-.3,1.12,-.15,.12,'dorange'); b.ball(.2,1.12,-.35,.12,'dorange'); b.ball(-.05,1.13,.1,.12,'yellow'); table(b,1.25,.3,.8,1.3,.9,'white'); b.cyl(1.2,1.02,.1,.22,.08,'azure'); b.cyl(1.3,1.02,.6,.22,.08,'azure')
@tpl('life_uz_new_lot_books')
def _(b):
    for x in(-1.2,.3): b.tile(x-.4,0,-.8,1.5,1.7,.4,'white'); [b.tile(x-.32+i*.17,y,-.5,.14,.4,.2,('dred','azure','yellow','green','dblue','orange','turq','cream')[(i+int(y*3))%8]) for y in(.25,.75,1.22) for i in range(8)]
    parasol(b,-.6,.5,2.5,1.1,'turq'); bx=.9; b.tile(bx-.5,.45,.3,1.1,.1,.4,'brown'); legs(b,bx-.5,.3,1.1,.4,.45,'black')
@tpl('life_uz_new_pave_bread')
def _(b):
    wheel(b,-.55,.0,.3,'black'); wheel(b,.55,.0,.3,'black'); b.tile(-.8,.5,-.32,1.6,.55,.64,'azure'); b.tile(-.86,1.05,-.34,1.72,.08,.68,'white')
    for i,(x,z) in enumerate(((-.5,-.05),(0,.05),(.5,-.05),(-.25,0),(.27,0))): b.cyl(x,1.13+(.14 if i>2 else 0),z,.27,.13,'dorange'); b.cyl(x,1.25+(.14 if i>2 else 0),z,.1,.03,'cream')
    b.tile(.8,.85,-.05,.4,.08,.1,'steel')
@tpl('life_uz_new_pave_bench')
def _(b): bench(b,'brown','azure'); b.cyl(1.42,0,-.05,.2,.5,'azure'); b.bush(1.42,-.05,'green',.45,.6)
@tpl('life_uz_new_pave_stop')
def _(b): shelter(b,'white','azure','turq')
# ---- American, old ----
@tpl('life_us_old_lot_smith')
def _(b):
    posts(b,-1.75,-1.3,3.5,2.0,2.7,'dbrown'); b.tile(-1.9,2.7,-1.45,3.8,.16,1.3,'brown'); b.tile(-1.9,2.55,-.2,3.8,.16,1.2,'brown'); b.box(-1.5,0,-1.1,1.3,1.0,1.0,'dgray'); fire(b,-.85,1.0,-.6,.5); b.box(-1.3,2.86,-1.0,.7,.9,.7,'lbrick')
    b.cyl(.5,0,.2,.26,.55,'brown'); b.tile(.2,.55,.02,.62,.16,.36,'black',MET); b.tile(.05,.68,.04,.9,.18,.32,'black',MET); barrel(b,1.35,-.8); wheel(b,1.55,.6,.55,'dorange')
@tpl('life_us_old_lot_wagon')
def _(b):
    for z in(-.75,.75):
        for x in(-1.1,1.1): b.cyl(x,0,z,.02,.02,'brown'); b.add(CYL,x,0,z*1.12,1.15,1.15,.13,'dorange',4); b.add(CYL,x,.42,z*1.14,.3,.3,.18,'dbrown',4)
    b.tile(-1.7,.65,-.7,3.4,.6,1.4,'brown')
    for i in range(6): x=-1.6+i*.55; b.tile(x,1.25,-.7,.5,.85,1.4,'cream'); b.tile(x,2.1,-.5,.5,.3,1.0,'white'); b.tile(x+.44,1.25,-.74,.08,.9,1.48,'tan')
@tpl('life_us_old_lot_store')
def _(b): stall(b,('cream','lgray'),('red','dorange','lime','yellow'),'dbrown',2.6); barrel(b,-1.45,1.2,'dbrown',.8); b.tile(-.9,3.0,.95,1.8,.6,.12,'dbrown'); b.tile(-.8,3.1,1.06,1.6,.4,.04,'cream')
@tpl('life_us_old_pave_porch')
def _(b): barrel(b,-.9,0); barrel(b,-1.35,.05,'dbrown',.7); b.tile(.1,.1,-.25,.12,.1,.6,'dbrown'); b.tile(.68,.1,-.25,.12,.1,.6,'dbrown'); legs(b,.1,-.22,.7,.5,.5,'dbrown',.15); b.tile(.08,.6,-.22,.74,.1,.52,'brown'); [b.tile(.1+i*.17,.7,-.3,.1,.85,.08,'brown') for i in range(5)]
@tpl('life_us_old_pave_trough')
def _(b): b.tile(-1.3,0,-.3,2,.55,.6,'brown'); b.tile(-1.2,.46,-.2,1.8,.1,.4,'water',WAT); b.cyl(1,0,0,.08,1.1,'dbrown'); b.cyl(1.55,0,0,.08,1.1,'dbrown'); b.tile(.9,.85,-.05,.75,.1,.1,'dbrown'); b.cyl(-1.45,0,0,.09,1.2,'dgray'); b.tile(-1.5,1.05,-.05,.5,.1,.1,'dgray')
@tpl('life_us_old_pave_board')
def _(b): b.cyl(-.75,0,0,.08,2.1,'dbrown'); b.cyl(.75,0,0,.08,2.1,'dbrown'); b.tile(-.9,.8,-.06,1.8,1.2,.12,'brown'); [b.tile(x,y,.06,.42,.5,.03,c) for x,y,c in((-.75,1.35,'cream'),(-.2,1.3,'tan'),(.35,1.38,'white'),(-.6,.88,'white'),(.1,.85,'cream'))]; b.tile(-1,2.05,-.15,2,.12,.3,'dbrown')
@tpl('life_us_old_rider')
def _(b): beast(b,'dorange','dbrown'); b.tile(-.42,1.44,-.4,.84,.12,.7,'dbrown'); rider(b,1.5,'cowboy')
# ---- American, modern ----
@tpl('life_us_new_lot_hotdog')
def _(b):
    for x in(-.9,.7): wheel(b,x,0,.34,'black',0,.12)
    b.tile(-1.2,.45,-.55,2.2,.95,1.1,'red'); b.tile(-1.2,.8,.56,2.2,.18,.04,'yellow'); b.tile(-1.26,1.4,-.6,2.32,.1,1.2,'steel',MET); b.tile(-.9,1.5,-.35,.9,.35,.6,'glass',WAT); b.cyl(.4,1.5,.1,.08,.35,'red'); b.cyl(.65,1.5,.1,.08,.35,'yellow'); parasol(b,.1,-.2,3.0,1.45,'yellow','red')
    b.tile(-.5,3.75,-.32,1.2,.22,.24,'dorange'); b.tile(-.6,3.85,-.26,1.4,.16,.12,'red'); b.cyl(1.5,0,.6,.25,.8,'green')
@tpl('life_us_new_lot_icecream')
def _(b):
    for x in(-1.1,1.1): b.add(CYL,x,0,.62,.66,.66,.2,'black',4); b.add(CYL,x,0,-.62,.66,.66,.2,'black',4)
    b.tile(-1.7,.35,-.75,2.5,1.75,1.5,'white'); b.tile(.8,.35,-.75,.95,.75,1.5,'pink'); b.tile(.8,1.1,-.68,.6,.8,1.36,'glass',WAT); b.tile(-1.7,.6,.76,2.5,.22,.03,'pink'); b.tile(-1.2,1.05,.76,1.4,.75,.04,'dgray'); awning(b,-1.3,1.85,.7,1.6,.6,('pink','white'),.08,False); b.cone(-.45,2.1,0,.01,.01,'tan'); b.cyl(-.45,2.1,0,.2,.5,'tan'); b.ball(-.45,2.85,0,.34,'pink'); b.ball(-.45,3.2,0,.24,'white'); b.ball(-.45,3.45,0,.1,'red')
@tpl('life_us_new_lot_lemonade')
def _(b): stall(b,('yellow','white'),('yellow','lime','yellow'),'white',2.5); b.tile(-1.1,2.95,1.05,2.2,.6,.1,'yellow'); b.cyl(-.6,1.1,.6,.18,.42,'glass',WAT)
@tpl('life_us_new_pave_hydrant')
def _(b): b.cyl(-.9,0,.05,.24,.1,'red'); b.cyl(-.9,.1,.05,.17,.6,'red'); b.ball(-.9,.8,.05,.17,'red'); b.tile(-1.15,.4,-.03,.5,.16,.16,'red'); legs(b,.1,-.26,.62,.52,.25,'dblue'); b.tile(.1,.22,-.26,.62,.95,.52,'blue'); b.cyl(.41,1.1,0,.26,.16,'blue'); b.tile(.2,.8,.27,.42,.16,.03,'white'); b.tile(1.0,0,-.22,.45,1.0,.44,'red'); b.tile(1.06,.45,.22,.33,.4,.03,'glass',WAT)
@tpl('life_us_new_pave_stop')
def _(b): bench(b,'green','black',2); b.cyl(1.35,0,0,.05,2.6,'steel'); b.tile(1.05,2.1,-.04,.6,.7,.08,'blue'); b.tile(1.13,2.25,.05,.44,.25,.02,'white')
# ---- British, old ----
@tpl('life_uk_old_lot_fish')
def _(b): stall(b,('blue','cream'),('steel','lblue','nougat','steel'),'dbrown'); barrel(b,1.5,1.25,'brown',.75)
@tpl('life_uk_old_lot_puppets')
def _(b):
    for i in range(6): b.tile(-.9+i*.3,0,-.7,.3,1.5,1.3,('red','cream')[i%2])
    for x in(-.9,.7): b.tile(x,1.5,-.7,.2,1.2,1.3,'red')
    b.tile(-.7,1.5,-.7,1.4,1.2,.1,'dblue'); b.tile(-1,2.7,-.8,2,.16,1.5,'red'); b.cone(0,2.86,-.05,.9,.7,'cream'); b.tile(-.95,1.42,.55,1.9,.12,.25,'yellow'); b.cone(-.3,1.55,.1,.18,.5,'red'); b.ball(-.3,2.2,.1,.15,'nougat'); b.cone(.32,1.55,.1,.18,.5,'azure'); b.ball(.32,2.2,.1,.15,'nougat')
    for x in(-.9,0,.9): b.tile(x-.35,.3,1.15,.7,.1,.25,'brown'); legs(b,x-.35,1.15,.7,.25,.3,'dbrown')
@tpl('life_uk_old_lot_veg')
def _(b): wheel(b,-1.0,-.3,.55,'dorange'); wheel(b,1.0,-.3,.55,'dorange'); b.tile(-1.5,.7,-1,3,.35,1.7,'green'); [crate(b,x,z,c,1.05,.85) for x,z,c in((-1,-.5,'red'),(0,-.5,'dorange'),(1,-.5,'lime'),(-1,.25,'green'),(0,.25,'cream'),(1,.25,'yellow'))]; posts(b,-1.5,-1,3,1.7,2.7,'dbrown'); awning(b,-1.65,2.7,-1.15,3.3,2.1,('green','cream'))
@tpl('life_uk_old_pave_flowers')
def _(b):
    for x in(-.9,-.3,.3,.9): b.cyl(x,0,0,.24,.5,'steel',MET)
    for i in range(12): b.flower(-1.05+i*.19,(-.1,.1,0)[i%3],('red','yellow','pink','white','dorange')[i%5],.35)
@tpl('life_uk_old_pave_churns')
def _(b): [ (b.cyl(x,0,z,.24,.7,'steel',MET),b.cyl(x,.7,z,.14,.22,'steel',MET),b.cyl(x,.9,z,.2,.07,'steel',MET)) for x,z in((-.9,0),(-.35,.05))]; crate(b,.5,0,'red'); crate(b,.6,0,'dorange',.5,.7); b.cyl(1.3,0,0,.24,.5,'brown')
@tpl('life_uk_old_rider')
def _(b): beast(b,'dbrown','black'); b.tile(-.42,1.44,-.4,.84,.12,.7,'dred'); rider(b,1.5,'top')
# ---- British, modern ----
@tpl('life_uk_new_lot_chips')
def _(b):
    for x in(-1.0,1.0): b.add(CYL,x,0,.66,.6,.6,.2,'black',4)
    b.tile(-1.75,.35,-.8,3.5,1.9,1.6,'dblue'); b.tile(-1.2,1.15,.8,2.4,.85,.05,'lamp',LAMP); b.tile(-1.3,1.02,.8,2.6,.1,.35,'white'); awning(b,-1.35,2.05,.78,2.7,.6,('dblue','white'),.08,False); b.tile(-1,2.25,.4,2,.55,.12,'white'); b.tile(-.7,2.38,.52,1.0,.26,.04,'orange'); b.cone(.62,2.38,.54,.14,.26,'orange')
@tpl('life_uk_new_lot_market')
def _(b): stall(b,('red','white'),('red','lime','orange','green','yellow'),'steel')
@tpl('life_uk_new_lot_tea')
def _(b):
    b.tile(-1.6,0,-1.2,1.7,2.3,1.2,'turq'); b.tile(-1.5,1.05,0,1.5,.8,.05,'lamp',LAMP); b.tile(-1.7,2.3,-1.3,1.9,.16,1.6,'white'); table(b,1.0,.4,.9,.9,.8,'white'); b.cyl(1,.92,.4,.14,.2,'red'); b.cyl(.35,0,.5,.18,.45,'red'); b.cyl(1.0,0,1.15,.18,.45,'red'); parasol(b,1.05,.38,2.5,1.0,'red')
@tpl('life_uk_new_pave_phone')
def _(b):
    b.tile(-.46,0,-.4,.92,.2,.8,'dred'); [b.tile(x,.2,z,.12,2.0,.12,'red') for x in(-.44,.32) for z in(-.38,.26)]; b.tile(-.34,.3,.28,.68,1.75,.04,'glass',WAT); b.tile(-.42,.3,-.28,.04,1.75,.56,'glass',WAT); b.tile(.38,.3,-.28,.04,1.75,.56,'glass',WAT); b.tile(-.36,.2,-.38,.72,1.95,.06,'red')
    for y in(.75,1.2,1.65): b.tile(-.36,y,.3,.72,.05,.05,'red')
    b.tile(-.48,2.15,-.42,.96,.28,.84,'red'); b.tile(-.36,2.2,.42,.72,.18,.03,'lamp',LAMP); b.tile(-.4,2.43,-.34,.8,.16,.68,'red'); b.cyl(1.2,0,0,.24,.12,'black'); b.cyl(1.2,.12,0,.22,1.05,'red'); b.cyl(1.2,1.15,0,.26,.1,'red'); b.tile(1.06,.95,.2,.28,.06,.04,'black')
@tpl('life_uk_new_pave_stop')
def _(b): shelter(b,'black','dgray','red')
@tpl('life_uk_new_pave_bench')
def _(b): bench(b,'dgreen','black'); b.cyl(1.4,0,0,.2,.8,'black'); b.cyl(1.4,.8,0,.23,.08,'yellow')

# ---- festivals ----
def flags(cs):
    def f(b):
        for x in(-3.75,3.75): b.cyl(x,.4,0,.08,4.7,'white'); b.ball(x,5.2,0,.14,'yellow')
        n=14
        for i in range(n):
            t=(i+.5)/n; x=-3.7+7.4*t; y=5.0-1.0*math.sin(math.pi*t); c=cs[i%len(cs)]; b.tile(x-.27,y-.03,-.03,.54,.05,.06,'white'); b.tile(x-.2,y-.36,-.02,.4,.34,.04,c); b.tile(x-.1,y-.56,-.02,.2,.2,.04,c)
            if i%2: b.ball(x+.26,y-.1,0,.09,'lamp',LAMP)
    return f
for e in('old','new'):
    for n,cs in(('uz',('azure','white','green','red')),('us',('red','white','blue')),('uk',('blue','white','red')),('xx',('red','yellow','azure','lime'))): tpl(f'life_{n}_{e}_flags')(flags(cs))
def navruz(b):
    b.cyl(0,.0,0,2.1,.12,'stone')
    for i in range(9): a=i*.698; b.add(BOX,1.0*math.cos(a),.1,1.0*math.sin(a),.52,.75,.52,'lbrick')
    fire(b,0,.1,0,.7); b.cyl(0,.75,0,.95,.2,'black',MET); b.cyl(0,.92,0,1.2,.42,'black',MET); b.cyl(0,1.28,0,1.08,.1,'dorange'); b.tile(-.05,1.25,-.1,.1,1.3,.1,'brown')
    for i in range(8): a=i*.785+.39; b.cyl(1.85*math.cos(a),.12,1.85*math.sin(a),.2,.16,'cream'); b.cyl(1.85*math.cos(a),.25,1.85*math.sin(a),.17,.22,'lime')
for e in('old','new'): tpl(f'life_uz_{e}_feast')(navruz)
@tpl('life_us_old_feast')
def _(b):
    b.slab(-1.8,0,-1.4,3.6,2.8,'brown',.6,n=1.2); posts(b,-1.8,-1.4,3.6,2.8,3.2,'white'); awning(b,-2,3.2,-1.6,4,3.2,('red','white','blue','white'))
    for i in range(6): b.tile(-1.8+i*.6,.15,1.4,.56,.4,.06,('red','white','blue')[i%3])
    b.cyl(-1.1,.6,-.6,.4,.6,'red'); b.cyl(-1.1,1.2,-.6,.42,.08,'cream'); b.tile(.6,.6,-.9,.9,.9,.4,'brown'); b.tile(.6,1.2,-.5,.9,.1,.2,'white')
@tpl('life_us_new_feast')
def _(b):
    b.slab(-1.8,0,-1.4,3.6,2.8,'dgray',.6,n=1.2); b.tile(-1.8,.6,-1.4,3.6,2.8,.16,'dblue')
    for x,y in((-1.3,2.7),(-.7,3.0),(-.1,2.7),(.5,3.0),(1.1,2.7),(-1.0,2.3),(.2,2.3),(.8,2.3)): b.ball(x,y,-1.2,.13,'white')
    for i in range(6): b.tile(-1.8+i*.6,.9+(i%2)*.35,-1.22,.5,.24,.06,('red','white')[i%2])
    for x in(-1.5,1.5): b.tile(x-.3,.6,-.9,.6,1.3,.6,'black'); b.cyl(x,1.0,-.3,.2,.05,'dgray')
    b.cyl(0,.6,.6,.05,1.2,'steel'); b.ball(0,1.85,.6,.1,'black'); [b.ball(x,3.75,-1.3,.15,'lamp',LAMP) for x in(-1.4,-.7,0,.7,1.4)]; b.tile(-1.8,3.4,-1.4,3.6,.22,.2,'steel')
@tpl('life_uk_old_feast')
def _(b):
    b.cyl(0,0,0,.7,.25,'stone'); b.cyl(0,.2,0,.13,5.2,'white'); [b.cyl(0,.5+i*.7,0,.145,.3,('red','blue')[i%2]) for i in range(7)]; b.cyl(0,5.1,0,.6,.16,'green'); b.ball(0,5.5,0,.24,'yellow')
    for i in range(8):
        a=i*.785; c=('red','yellow','azure','pink','lime','white','orange','blue')[i]
        for k in range(7): t=k/6; b.ball((.5+1.6*t)*math.cos(a),5.0-3.3*t+.7*math.sin(math.pi*t),(.5+1.6*t)*math.sin(a),.09,c)
@tpl('life_uk_new_feast')
def _(b):
    b.cyl(0,0,0,1.7,.1,'dgray')
    for i in range(10): a=i*.628; b.add(CYL,.75*math.cos(a),.1,.75*math.sin(a),.24,1.5,.24,('brown','dbrown')[i%2]); 
    for i in range(6): a=i*1.047+.3; b.add(CYL,.35*math.cos(a),.5,.35*math.sin(a),.22,1.9,.22,'brown')
    fire(b,0,1.0,0,1.7); fire(b,.3,.4,.5,1.1); fire(b,-.4,.3,-.4,1.1)
for e in('old','new'):
    def feast(b): b.slab(-1.8,0,-1.4,3.6,2.8,'tan',.6,n=1.2); posts(b,-1.8,-1.4,3.6,2.8,3.2,'white'); awning(b,-2,3.2,-1.6,4,3.2,('red','yellow','azure','lime')); b.cyl(-1,.6,-.5,.4,.6,'yellow'); b.cyl(-1,1.2,-.5,.42,.08,'cream')
    tpl(f'life_xx_{e}_feast')(feast)

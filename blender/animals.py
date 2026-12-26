"""Animals as separate parts. Bodies stand on y=0, heads and legs hang from their joint at the origin. They face +z."""
from town import tpl
A={}
def animal(n,**k): A[n]=k
def leg(n,h,w,c,hoof):
    tpl(n+'_leg')(lambda b:(b.tile(-w/2,-h+.12,-w/2,w,h-.02,w,c),b.tile(-w/2-.01,-h,-w/2-.01,w+.02,.14,w+.04,hoof)))
# deer
@tpl('deer_body')
def _(b):
    b.tile(-.3,.95,-.85,.6,.66,1.7,'dorange'); b.tile(-.26,.88,-.7,.52,.12,1.4,'tan'); b.tile(-.24,1.5,-.8,.48,.16,1.45,'brown'); b.tile(-.1,1.3,-1.02,.2,.34,.2,'white')
    for x,z in((-.12,-.3),(.1,.1),(-.05,.4),(.12,-.55)): b.cyl(x,1.65,z,.05,.03,'tan')
@tpl('deer_head')
def _(b):
    b.add(1,0,-.05,.12,.3,.85,.34,'dorange'); b.tile(-.17,.72,.05,.34,.36,.55,'dorange'); b.tile(-.11,.74,.58,.22,.22,.24,'tan'); b.tile(-.05,.86,.8,.1,.08,.04,'black')
    for s in(-1,1):
        b.tile(s*.19-.02 if s>0 else -.21,.88,.3,.03,.09,.09,'black'); b.tile(s*.26-.1,1.0,.12,.2,.1,.08,'dorange')
        b.tile(s*.14-.035,1.05,.14,.07,.62,.07,'tan'); b.tile(s*.26-.12,1.42,.14,.24,.06,.07,'tan'); b.tile(s*.36-.035,1.42,.14,.07,.36,.07,'tan'); b.tile(s*.14-.035,1.25,.2,.07,.07,.26,'tan')
leg('deer',1.0,.17,'dorange','dbrown'); animal('deer',legs=[(.2,1.0,.62),(-.2,1.0,.62),(.2,1.0,-.65),(-.2,1.0,-.65)],head=(0,1.35,.72),graze=1.75,walk=1.5,run=9,step=.55)
# rabbit
@tpl('rabbit_body')
def _(b):
    b.tile(-.17,.06,-.34,.34,.34,.5,'lgray'); b.tile(-.14,.2,.08,.28,.3,.3,'lgray'); b.tile(-.05,.26,.36,.1,.07,.04,'pink'); b.cyl(0,.18,-.4,.1,.16,'white'); b.tile(-.17,0,-.3,.12,.08,.4,'white'); b.tile(.05,0,-.3,.12,.08,.4,'white')
    for s in(-1,1): b.tile(s*.08-.04,.48,.12,.08,.36,.06,'lgray'); b.tile(s*.15-.01,.34,.24,.02,.07,.07,'black')
animal('rabbit',hop=.42,walk=1.7,run=8)
# boar
@tpl('boar_body')
def _(b): b.tile(-.36,.42,-.8,.72,.72,1.5,'dbrown'); b.tile(-.1,1.1,-.75,.2,.14,1.4,'black'); b.tile(-.04,.8,-.98,.08,.08,.2,'black'); b.tile(-.3,.36,-.65,.6,.1,1.2,'brown')
@tpl('boar_head')
def _(b):
    b.tile(-.26,-.3,0,.52,.55,.5,'dbrown'); b.tile(-.15,-.3,.48,.3,.3,.3,'brown'); b.tile(-.1,-.22,.77,.2,.16,.04,'pink')
    for s in(-1,1): b.tile(s*.19-.03,-.3,.6,.06,.24,.08,'white'); b.tile(s*.2-.07,.22,.1,.14,.18,.06,'black'); b.tile(s*.27-.01,.02,.3,.02,.07,.07,'black')
leg('boar',.5,.2,'dbrown','black'); animal('boar',legs=[(.22,.5,.5),(-.22,.5,.5),(.22,.5,-.55),(-.22,.5,-.55)],head=(0,.85,.66),graze=.45,walk=1.2,run=6,step=.6)
# fox
@tpl('fox_body')
def _(b): b.tile(-.17,.36,-.5,.34,.34,.95,'orange'); b.tile(-.13,.33,.1,.26,.12,.34,'white'); b.add(4,0,.42,-.85,.3,.3,.62,'orange',4); b.tile(-.09,.48,-1.24,.18,.18,.2,'white')
@tpl('fox_head')
def _(b):
    b.tile(-.18,-.08,0,.36,.32,.3,'orange'); b.tile(-.09,-.08,.29,.18,.15,.24,'white'); b.tile(-.035,.02,.52,.07,.06,.04,'black')
    for s in(-1,1): b.add(2,s*.12,.23,.08,.12,.2,.07,'orange',0); b.tile(s*.19-.01,.08,.18,.02,.06,.06,'black')
leg('fox',.4,.1,'orange','black'); animal('fox',legs=[(.11,.4,.33),(-.11,.4,.33),(.11,.4,-.38),(-.11,.4,-.38)],head=(0,.62,.42),graze=.5,walk=1.9,run=7.6,step=.7)
# bear
@tpl('bear_body')
def _(b): b.tile(-.62,.75,-1.15,1.24,1.05,2.2,'brown'); b.tile(-.52,1.7,-.2,1.04,.24,1.1,'brown'); b.tile(-.5,.68,-1,1,.12,1.9,'dbrown'); b.tile(-.12,1.4,-1.28,.24,.24,.16,'dbrown')
@tpl('bear_head')
def _(b):
    b.tile(-.42,-.4,0,.84,.74,.6,'brown'); b.tile(-.2,-.38,.58,.4,.34,.32,'nougat'); b.tile(-.09,-.14,.89,.18,.12,.05,'black')
    for s in(-1,1): b.add(3,s*.3,.3,.16,.26,.2,.14,'dbrown',4); b.tile(s*.22-.04,.06,.59,.08,.08,.03,'black')
leg('bear',.85,.38,'brown','dbrown'); animal('bear',legs=[(.38,.85,.75),(-.38,.85,.75),(.38,.85,-.8),(-.38,.85,-.8)],head=(0,1.55,1.0),graze=.7,walk=1.1,run=4.5,step=.45)
# cow
@tpl('cow_body')
def _(b):
    b.tile(-.45,.75,-1,.9,.85,2,'white'); b.tile(-.47,1.0,-.75,.3,.55,.6,'black'); b.tile(.17,1.1,-.1,.3,.45,.7,'black'); b.tile(-.3,1.59,-.5,.6,.03,.7,'black'); b.tile(-.18,.6,-.65,.36,.18,.4,'pink'); b.tile(-.04,.8,-1.1,.08,.75,.08,'black')
@tpl('cow_head')
def _(b):
    b.tile(-.26,-.25,.02,.52,.58,.5,'white'); b.tile(-.27,.05,.05,.2,.3,.3,'black'); b.tile(-.22,-.27,.5,.44,.3,.2,'pink')
    for s in(-1,1): b.tile(s*.24-.035,.32,.12,.07,.2,.07,'cream'); b.tile(s*.36-.1,.14,.1,.2,.1,.07,'black'); b.tile(s*.27-.01,.08,.36,.02,.09,.09,'black')
leg('cow',.8,.22,'white','black'); animal('cow',legs=[(.28,.8,.72),(-.28,.8,.72),(.28,.8,-.75),(-.28,.8,-.75)],head=(0,1.4,.95),graze=1.15,walk=.8,run=3.5,step=.5,farm=1)
# sheep
@tpl('sheep_body')
def _(b):
    b.box(-.45,.45,-.65,.9,.62,1.3,'cream'); 
    for x in(-.24,.24):
        for z in(-.42,0,.42): b.cyl(x,1.02,z,.24,.2,'white')
    for z in(-.4,.05): b.add(3,-.48,.55,z,.42,.42,.12,'white',5); b.add(3,.48,.55,z,.42,.42,.12,'white',5)
    b.cyl(0,.75,-.7,.14,.2,'white')
@tpl('sheep_head')
def _(b):
    b.tile(-.17,-.22,0,.34,.42,.4,'black'); b.cyl(0,.18,.14,.2,.16,'white')
    for s in(-1,1): b.tile(s*.26-.09,.02,.08,.18,.08,.08,'black'); b.tile(s*.18-.01,.02,.26,.02,.07,.07,'white')
leg('sheep',.5,.14,'black','dgray'); animal('sheep',legs=[(.26,.5,.42),(-.26,.5,.42),(.26,.5,-.42),(-.26,.5,-.42)],head=(0,.92,.62),graze=.8,walk=.8,run=4,step=.7,farm=1)
# chicken
@tpl('chicken_body')
def _(b):
    b.tile(-.16,.2,-.22,.32,.3,.42,'white'); b.tile(-.1,.42,-.34,.2,.24,.16,'white'); b.tile(-.09,.42,.1,.18,.32,.16,'white'); b.tile(-.03,.72,.08,.06,.12,.2,'red'); b.tile(-.04,.55,.26,.08,.07,.12,'orange'); b.tile(-.03,.45,.25,.06,.09,.05,'red')
    for s in(-1,1): b.tile(s*.1-.02,0,-.02,.04,.22,.04,'orange'); b.tile(s*.1-.04,0,-.02,.08,.03,.14,'orange'); b.tile(s*.18-.02,.26,-.16,.04,.18,.3,'cream'); b.tile(s*.095-.005,.62,.17,.01,.05,.05,'black')
animal('chicken',peck=1,walk=1.0,run=4,farm=1)
# gull
@tpl('gull_body')
def _(b): b.tile(-.13,-.1,-.4,.26,.22,.8,'white'); b.tile(-.1,-.02,.36,.2,.2,.24,'white'); b.tile(-.03,.03,.58,.06,.07,.18,'yellow'); b.tile(-.15,-.03,-.66,.3,.05,.3,'lgray')
@tpl('gull_wing')
def _(b): b.tile(0,-.03,-.2,.75,.06,.42,'lgray'); b.tile(.73,-.025,-.18,.6,.05,.3,'white'); b.tile(1.3,-.02,-.14,.26,.04,.2,'black')

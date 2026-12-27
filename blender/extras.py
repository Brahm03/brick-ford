"""People, vehicles, trees and streets that differ between nations."""
import math
from kit import *
import town
from town import wheels,road
def person(b,legs,hat,skin='nougat'):
    old=legs=='brown'
    b.cyl(-.13,0,0,.13,.5,legs); b.cyl(.13,0,0,.13,.5,legs); b.cone(0,.42,0,.4,1.08,'paint',PAINT); b.ball(0,1.55,0,.27,skin)
    if hat=='doppi': b.tile(-.24,1.72,-.24,.48,.24,.48,'black'); b.tile(-.25,1.78,-.1,.5,.09,.2,'white'); b.tile(-.1,1.78,-.25,.2,.09,.5,'white')
    if hat=='cowboy': b.cyl(0,1.68,0,.5,.07,'brown'); b.cyl(0,1.74,0,.27,.28,'brown'); b.cyl(0,1.75,0,.29,.07,'black')
    if hat=='cap': b.cyl(0,1.66,0,.28,.2,'dblue'); b.tile(-.2,1.68,.2,.4,.06,.32,'dblue')
    if hat=='top': b.cyl(0,1.68,0,.42,.06,'black'); b.cyl(0,1.73,0,.26,.44,'black'); b.cyl(0,1.75,0,.27,.08,'dred')
    if hat=='flat': b.cyl(0,1.68,0,.33,.12,'dgray'); b.tile(-.22,1.68,.15,.44,.07,.3,'dgray')
def people(TPL,nat,hat,hat2=None):
    TPL(nat+'_old_person')(lambda b:person(b,'brown',hat)); TPL(nat+'_new_person')(lambda b:person(b,'dblue',hat2 or hat))
def poplar(TPL,nat):
    def f(b): b.cyl(0,0,0,.26,1.4,'tan'); [b.cyl(0,1.2+k*.95,0,(.62,.82,.86,.8,.7,.55,.36)[k],1.0,'olive' if k%3==1 else 'green') for k in range(7)]
    for e in('old','new'): TPL(f'{nat}_{e}_tree_pine')(f)
def recolor_roads(pre,era,m,line=None):
    if not m and not line: return
    for k in range(16):
        b=Build(f'{pre}_road_{k}',1); road(b,k,era); mm={CI[a]:CI[c] for a,c in m.items()}
        cross=sum(bool(k&q) for q in(1,2,4,8))>=3
        for q in b.b:
            q[7]=mm.get(q[7],q[7])
            if line and not cross and q[7]==CI['white'] and q[5]<.05: q[7]=CI[line]
        town.T[b.name]=b
def dirt_roads(pre):
    for k in range(16):
        b=Build(f'{pre}_road_{k}',1); r=b.r; b.slab(-4,0,-4,8,8,'mud',.2,n=4)
        for q in range(9): b.tile(r.uniform(-2.4,1.6),.2,r.uniform(-2.4,1.6),r.uniform(.5,1.1),.025,r.uniform(.4,.9),r.choice(['dtan','sand']))
        n,e,s,w=[bool(k&q) for q in(1,2,4,8)]; c=1.3
        def walk(x,z,ww,dd):
            L=max(ww,dd); n2=max(1,round(L/.9)); 
            for i in range(n2):
                cc=('dorange','brown','dorange')[(i)%3]
                b.tile(x+i*ww/n2,.2,z,ww/n2,.34,dd,cc) if ww>dd else b.tile(x,.2,z+i*dd/n2,ww,.34,dd/n2,cc)
        for x in(-4,4-c):
            for z in(-4,4-c): walk(x,z,c,c)
        L=8-2*c
        if not n: walk(-4+c,-4,L,c)
        if not s: walk(-4+c,4-c,L,c)
        if not w: walk(-4,-4+c,c,L)
        if not e: walk(4-c,-4+c,c,L)
        if k in(5,10): (b.lamp(-3.4,-3.4))
        town.T[b.name]=b
def bus(b,c,roof):
    wheels(b,(-.9,.9),(-2,2),.38); b.tile(-1,.3,-3,2,.9,6,c); b.tile(-.95,1.2,-2.95,1.9,.95,5.9,'glass',WAT); b.tile(-1,2.15,-3,2,.35,6,roof); b.tile(-.7,2.5,-1.4,1.4,.25,2.6,'lgray')
    for z in(-2.9,-1.4,0,1.4,2.75): b.tile(-1,1.2,z,2,.95,.14,c)
    for x in(-.85,.5): b.tile(x,.5,2.98,.35,.22,.08,'lamp',LAMP)
    b.tile(-.7,1.95,2.98,1.4,.3,.08,'orange')
def minivan(b): # tiny white van seen all over Tashkent
    wheels(b,(-.68,.68),(-1.05,1.05),.32); b.tile(-.72,.28,-1.65,1.44,.75,3.3,'white'); b.tile(-.68,1.03,-1.6,1.36,.72,2.75,'glass',WAT); b.tile(-.72,1.75,-1.65,1.44,.18,2.8,'white'); b.tile(-.68,1.03,1.1,1.36,.35,.5,'white')
    for z in(-1.65,-.6,.5): b.tile(-.73,1.03,z,1.46,.72,.16,'white')
    for x in(-.62,.34): b.tile(x,.55,1.63,.28,.2,.08,'lamp',LAMP)
def pickup(b):
    wheels(b,(-.85,.85),(-1.45,1.35),.42); b.tile(-.92,.36,-2.3,1.84,.65,4.5,'paint',PAINT); b.tile(-.8,1.0,-.3,1.6,.72,1.4,'glass',WAT); b.tile(-.86,1.7,-.3,1.72,.16,1.35,'paint',PAINT)
    for x in(-.92,.78): b.tile(x,1,-2.3,.14,.32,1.95,'paint',PAINT)
    b.tile(-.9,1,-2.3,1.8,.32,.14,'paint',PAINT); b.tile(-.9,.42,2.2,1.8,.25,.12,'steel',MET)
    for x in(-.8,.45): b.tile(x,.68,2.18,.35,.22,.08,'lamp',LAMP)
def schoolbus(b):
    wheels(b,(-.95,.95),(-1.9,1.9),.42); b.tile(-1.02,.34,-3,2.04,1,5,'yellow'); b.tile(-.97,1.34,-2.95,1.94,.8,4.9,'glass',WAT); b.tile(-1.02,2.14,-3,2.04,.3,5,'yellow'); b.tile(-.8,.34,2,1.6,.95,1.1,'yellow'); b.tile(-1.04,.78,-3,2.08,.12,5,'black')
    for z in(-3,-1.8,-.6,.6,1.8): b.tile(-1.02,1.34,z,2.04,.8,.18,'yellow')
    for x in(-.75,.4): b.tile(x,.6,3.08,.35,.25,.08,'lamp',LAMP); b.tile(x,2.2,1.98,.3,.18,.08,'red')
def wagon(b): # covered wagon
    for x in(-.9,.9):
        for z,r in((-1.9,.55),(-.3,.45)): b.add(CYL,x,0,z,2*r,2*r,.16,'dorange',5); b.add(CYL,x*1.08,r*.7,z,.3,.3,.12,'dbrown',5)
    b.tile(-.75,.7,-2.6,1.5,.65,2.9,'brown')
    for k in range(5): b.add(CYL,0,1.1,-2.3+k*.55,1.55,1.55,.5,'cream' if k%2 else 'white',4)
    for q in(-.45,.45): # two horses
        b.tile(q-.27,.85,.9,.54,.7,1.5,'brown' if q<0 else 'dbrown')
        for x in(-.2,.05):
            for z in(1,2.15): b.tile(q+x,0,z,.15,.85,.16,'dbrown')
        b.tile(q-.16,1.35,2.2,.32,.85,.4,'brown' if q<0 else 'dbrown'); b.tile(q-.16,1.95,2.4,.32,.36,.7,'brown' if q<0 else 'dbrown'); b.tile(q-.06,1.5,2.05,.12,.8,.18,'black')
    b.tile(-.06,.9,.3,.12,.12,2,'dbrown'); b.ball(0,2,.2,.24,'nougat'); b.cone(0,1.3,.2,.3,.6,'blue'); b.cyl(0,2.15,.2,.36,.06,'straw')
def cab(b): # black cab
    wheels(b,(-.75,.75),(-1.1,1.1),.36); b.tile(-.8,.3,-1.8,1.6,.72,3.6,'black'); b.tile(-.7,1.02,-1.55,1.4,.66,2.2,'glass',WAT); b.tile(-.74,1.66,-1.6,1.48,.24,2.2,'black'); b.tile(-.3,1.9,-.1,.6,.2,.3,'orange',LAMP)
    for z in(-1.58,-.55,.52): b.tile(-.74,1.02,z,1.48,.66,.13,'black')
    for x in(-.68,.38): b.tile(x,.55,1.78,.3,.26,.08,'lamp',LAMP)
    b.tile(-.3,.4,1.78,.6,.5,.08,'steel',MET)
def doubledecker(b):
    wheels(b,(-.9,.9),(-1.9,1.9),.42); b.tile(-1,.3,-2.9,2,.85,5.8,'red'); b.tile(-.95,1.15,-2.85,1.9,.8,5.7,'glass',WAT); b.tile(-1,1.95,-2.9,2,.6,5.8,'red'); b.tile(-.95,2.55,-2.85,1.9,.8,5.7,'glass',WAT); b.tile(-1,3.35,-2.9,2,.3,5.8,'red'); b.tile(-1.02,2.05,-1.6,2.04,.35,3,'yellow')
    for z in(-2.9,-1.5,-.05,1.4,2.75): b.tile(-1,1.15,z,2,.8,.14,'red'); b.tile(-1,2.55,z,2,.8,.14,'red')
    b.tile(-.7,2.05,2.88,1.4,.36,.08,'black')
    for x in(-.85,.5): b.tile(x,.5,2.88,.35,.22,.08,'lamp',LAMP)

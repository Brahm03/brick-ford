import bpy, sys, json, math, random, time
import numpy as np
from town import T
import wonders,os
from animals import A
NAT=os.environ.get('NAT')   # NAT=uz builds only that nation's pack
if NAT: __import__(NAT); T={k:v for k,v in T.items() if k.startswith(NAT+'_')}
from kit import *
B=.045
def srgb(h):
    v=np.array([int(h[i:i+2],16)/255 for i in(0,2,4)]); return np.where(v<=.04045,v/12.92,((v+.055)/1.055)**2.4)
LIN=[srgb(v) for v in COL.values()]; NAMES=list(COL)
class M:
    def __init__(s): s.v=[];s.n=[];s.c=[];s.u=[];s.f=[]
    def add(s,V,N,F,col,u):
        o=len(s.v); s.v+=[tuple(x) for x in V]; s.n+=[tuple(x) for x in N]; s.c+=[tuple(col)]*len(V); s.u+=[u]*len(V); s.f+=[tuple(i+o for i in f) for f in F]
def chamfer(w,h,d,keep):
    """24-vertex rounded box, base at y=0. Vertex normals are face normals, so the bevels shade round."""
    hw,hd=w/2,d/2; b=min(B,w*.2,h*.2,d*.2); V=[];N=[];F=[]
    lo=np.array([-hw,0,-hd]);hi=np.array([hw,h,hd]); idx={}
    for ax in range(3):
        for sg in(0,1):
            for a in(0,1):
                for c in(0,1):
                    k=[0,0,0];o=[(ax+1)%3,(ax+2)%3];k[ax]=sg;k[o[0]]=a;k[o[1]]=c
                    p=np.where(np.array(k)==1,hi,lo).astype(float)
                    for q,t in zip(o,(a,c)): p[q]+= -b if t else b
                    idx[(ax,tuple(k))]=len(V);V.append(p);n=np.zeros(3);n[ax]=1 if sg else -1;N.append(n)
    def quad(a,ref):
        pa=[V[i] for i in a]; nn=np.cross(pa[1]-pa[0],pa[2]-pa[0]); F.append(a if np.dot(nn,ref)>0 else a[::-1])
    for ax in range(3):
        for sg in(0,1):
            if not keep[ax*2+sg]: continue
            o=[(ax+1)%3,(ax+2)%3]; r=[]
            for a,c in((0,0),(1,0),(1,1),(0,1)): k=[0,0,0];k[ax]=sg;k[o[0]]=a;k[o[1]]=c;r.append(idx[(ax,tuple(k))])
            n=np.zeros(3);n[ax]=1 if sg else -1;quad(r,n)
    for ax in range(3):
        o=[(ax+1)%3,(ax+2)%3]
        for a in(0,1):
            for c in(0,1):
                if not(keep[o[0]*2+a] or keep[o[1]*2+c]) or (o[0]==1 and a==0) or (o[1]==1 and c==0): continue
                k0=[0,0,0];k0[o[0]]=a;k0[o[1]]=c;k1=list(k0);k1[ax]=1
                n=np.zeros(3);n[o[0]]=2*a-1;n[o[1]]=2*c-1
                quad([idx[(o[0],tuple(k0))],idx[(o[0],tuple(k1))],idx[(o[1],tuple(k1))],idx[(o[1],tuple(k0))]],n)
    for x in(0,1):
        for z in(0,1):
            if keep[x] or keep[4+z] or keep[3]:
                k=(x,1,z); quad([idx[(0,k)],idx[(1,k)],idx[(2,k)]],np.array([2*x-1,1,2*z-1]))
    return V,N,F
def lathe(prof,seg,cap=True):
    """prof: (r,y,nr,ny) from bottom to top."""
    V=[];N=[];F=[]
    for r,y,nr,ny in prof:
        for i in range(seg):
            a=2*math.pi*i/seg; V.append(np.array([r*math.cos(a),y,r*math.sin(a)]));N.append(np.array([nr*math.cos(a),ny,nr*math.sin(a)]))
    for k in range(len(prof)-1):
        for i in range(seg): j=(i+1)%seg; F.append([k*seg+i,(k+1)*seg+i,(k+1)*seg+j,k*seg+j])
    if cap: k=len(prof)-1; F.append([k*seg+i for i in range(seg)][::-1])
    return V,N,F
def stud(seg=10): return lathe([(.3,0,1,0),(.3,.17,1,0),(.27,.2,0,1)],seg)
OPA=(PLA,MET,PAINT)
def mesh(b,studs=True):
    m=M(); rnd=random.Random(b.name); L=b.b
    A=np.array([[x[1]-x[4]/2,x[2],x[3]-x[6]/2,x[1]+x[4]/2,x[2]+x[5],x[3]+x[6]/2] for x in L]); 
    solid=np.array([x[0] in(BOX,TILE) and x[9] in OPA for x in L]); anyb=np.array([x[9]!=WAT and x[0]!=CONE for x in L])
    def inside(p,mask,me): 
        q=mask&np.all((A[:,:3]<=p+1e-3)&(A[:,3:]>=p-1e-3),axis=1); q[me]=False; return q.any()
    for bi,(sh,x,y,z,w,h,d,ci,rot,mat) in enumerate(L):
        nm=NAMES[ci]; col=LIN[ci]*(1+rnd.uniform(-.045,.045)); u=(rnd.random() if mat==WIN else 1.0, 1-(mat+.5)/8)
        P0=np.array([x,y,z]); parts=[]
        if sh in(BOX,TILE):
            keep=[]
            for ax in range(3):
                for sg in(0,1):
                    o=[(ax+1)%3,(ax+2)%3]; hid=True
                    if ax==1 and sg==0 and y<.01: keep.append(False); continue
                    for fa in(.08,.5,.92):
                        for fc in(.08,.5,.92):
                            p=np.zeros(3); p[ax]=A[bi,ax+3*sg]+(.03 if sg else -.03)
                            p[o[0]]=A[bi,o[0]]*(1-fa)+A[bi,o[0]+3]*fa; p[o[1]]=A[bi,o[1]]*(1-fc)+A[bi,o[1]+3]*fc
                            if not inside(p,solid,bi): hid=False;break
                        if not hid:break
                    keep.append(not hid)
            if any(keep): parts.append(chamfer(w-.012,h-(.012 if h>.15 else 0),d-.012,keep))
            if sh==BOX and keep[3] and studs:
                nx,nz=max(1,round(w)),max(1,round(d)); nx=min(nx,int(w+.25) or 1); nz=min(nz,int(d+.25) or 1)
                for i in range(nx):
                    for j in range(nz):
                        q=np.array([-w/2+(i+.5)*w/nx,h,-d/2+(j+.5)*d/nz])
                        if inside(P0+q+np.array([0,.1,0]),anyb,bi): continue
                        V,N,F=stud(); parts.append(([v+q-np.array([0,.012,0]) for v in V],N,F))
        elif sh==SLOPE:
            run,wd=(d,w) if rot in(0,2) else (w,d); lip=min(.26,h*.3); g=.008; q=wd/2-g; r=run/2
            prof=[(-r+g,0),(r-g,0),(r-g,lip),(-r+g,h)] # along fall direction
            V=[];N=[];F=[]
            def face(ps,n): o=len(V);V.extend(np.array(p,float) for p in ps);N.extend([np.array(n,float)]*len(ps));F.append(list(range(o,o+len(ps))))
            nl=math.hypot(run,h-lip); sn=(0,run/nl,(h-lip)/nl)
            face([(-q,prof[3][1],prof[3][0]),(-q,prof[2][1],prof[2][0]),(q,prof[2][1],prof[2][0]),(q,prof[3][1],prof[3][0])],sn)
            face([(-q,lip,r-g),(-q,0,r-g),(q,0,r-g),(q,lip,r-g)],(0,0,1))
            face([(q,h,-r+g),(q,0,-r+g),(-q,0,-r+g),(-q,h,-r+g)],(0,0,-1))
            face([(q,p[1],p[0]) for p in prof][::-1],(1,0,0)); face([(-q,p[1],p[0]) for p in prof],(-1,0,0))
            face([(-q,0,-r+g),(q,0,-r+g),(q,0,r-g),(-q,0,r-g)],(0,-1,0))
            a={0:0,1:math.pi/2,2:math.pi,3:-math.pi/2}[rot]; c,s=math.cos(a),math.sin(a); R=np.array([[c,0,s],[0,1,0],[-s,0,c]])
            parts.append(([R@v for v in V],[R@n for n in N],F))
        else:
            if rot in(4,5): r,ln=w/2,d
            else: r,ln=w/2,h
            seg=8 if r<.2 else 12 if r<.7 else 18 if r<1.6 else 28
            if sh==CYL: e=min(.06,ln*.25,r*.3); V,N,F=lathe([(r,0,1,0),(r,ln-e,1,0),(r-e,ln,0,1)],seg)
            elif sh==CONE:
                tr=.5 if mat==PAINT else .42 if nm in('green','dgreen','lime') else .3 if nm in('yellow','straw') and r<.4 else .05
                k=math.hypot(ln,r*(1-tr)); a,c=ln/k,r*(1-tr)/k; V,N,F=lathe([(r,0,a,c),(r,min(.12,ln*.1),a,c),(r*tr,ln,a,c),(r*tr*.7,ln+.02,0,1)],seg)
            else:
                pr=[(r*math.sin(t),r-r*math.cos(t),math.sin(t),-math.cos(t)) for t in np.linspace(.15,math.pi-.02,8)]; V,N,F=lathe(pr,seg)
            if rot==4: R=np.array([[1,0,0],[0,0,-1],[0,1,0]],float); V=[R@(v-np.array([0,ln/2,0]))+np.array([0,r,0]) for v in V]; N=[R@n for n in N]
            if rot==5: R=np.array([[0,1,0],[-1,0,0],[0,0,1]],float); V=[R@(v-np.array([0,ln/2,0]))+np.array([0,r,0]) for v in V]; N=[R@n for n in N]
            if rot in(4,5): # second cap
                o=len(V); lo=[v.copy() for v in V[:seg]]; ax=2 if rot==4 else 0; n=np.zeros(3); n[ax]=np.sign(lo[0][ax]) or 1; V+=lo; N+=[n]*seg
                fl=list(range(o,o+seg)); nn=np.cross(lo[1]-lo[0],lo[2]-lo[0]); F.append(fl if np.dot(nn,n)>0 else fl[::-1])
            parts.append((V,N,F))
            if sh==CYL and rot==0 and r>=.42 and mat!=WAT and studs:
                k=int(r-.05)
                off=[0] if r<.95 else [i-.5 for i in range(-k+1,k+1)]
                for i in off:
                    for j in off:
                        if math.hypot(i,j)+.32>r: continue
                        q=np.array([i,h,j])
                        if inside(P0+q+np.array([0,.1,0]),np.ones(len(L),bool),bi): continue
                        SV,SN,SF=stud(8); parts.append(([v+q for v in SV],SN,SF))
        ax,az,ay=(rnd.gauss(0,.0035) for _ in range(3)) # real bricks never sit perfectly flush
        R=np.array([[1,-az,ay],[az,1,-ax],[-ay,ax,1]]) if max(w,h,d)<7 else np.eye(3)
        for V,N,F in parts: m.add([R@v+P0 for v in V],[R@n for n in N],F,col,u)
    return m
def blade(m):
    """Swept wind turbine blades: three twisted tapering aerofoils."""
    for k in range(3):
        V=[];N=[];F=[];S=12;C=10; a0=k*2*math.pi/3
        for i in range(S+1):
            t=i/S; y=.3+7.4*t; ch=(.35+.55*math.sin(min(1,t*4+.15)*math.pi/2))*(1-.82*t); th=.16*(1-.75*t); tw=.6*(1-t)**2+.05
            for j in range(C):
                a=2*math.pi*j/C; px=ch*.5*math.cos(a)-ch*.18; pz=th*math.sin(a)*(1+.4*math.cos(a)); x=px*math.cos(tw)-pz*math.sin(tw); z=px*math.sin(tw)+pz*math.cos(tw)
                nx,nz=math.cos(a)*th,math.sin(a)*ch; q=math.hypot(nx,nz); nx/=q;nz/=q; nx,nz=nx*math.cos(tw)-nz*math.sin(tw),nx*math.sin(tw)+nz*math.cos(tw)
                c,s=math.cos(a0),math.sin(a0); V.append(np.array([x*c-y*s,x*s+y*c,z])); N.append(np.array([nx*c,nx*s,nz]))
        for i in range(S):
            for j in range(C): q=(j+1)%C; F.append([(i+1)*C+j,(i+1)*C+q,i*C+q,i*C+j])
        F.append([S*C+j for j in range(C)][::-1]); m.add(V,N,F,LIN[CI['white']],(1.0,1-(PLA+.5)/8))
def tobl(p): return (p[0],-p[2],p[1])
def make(name,m):
    me=bpy.data.meshes.new(name); me.from_pydata([tobl(v) for v in m.v],[],m.f); me.validate(clean_customdata=False)
    for p in me.polygons: p.use_smooth=True
    me.normals_split_custom_set_from_vertices([tobl(np.array(n)/max(1e-9,np.linalg.norm(n))) for n in m.n])
    ao=me.color_attributes.new('AO','FLOAT_COLOR','POINT'); me.color_attributes.active_color=ao; me.color_attributes.render_color_index=0
    ob=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(ob); me.materials.append(MAT); return ob
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.device='CPU'; sc.cycles.samples=40; sc.world=bpy.data.worlds.new('w'); sc.world.light_settings.distance=5
MAT=bpy.data.materials.new('brick'); sc.render.bake.target='VERTEX_COLORS'
only=sys.argv[1:] 
bpy.ops.mesh.primitive_plane_add(size=60,location=(0,0,-.001)); plane=bpy.context.object
info={};groups={NAT+'-old':[],NAT+'-new':[]} if NAT else {'old':[],'new':[],'common':[]};t0=time.time();tris=0
for name,b in T.items():
    if only and name not in only: continue
    m=mesh(b); 
    if name=='blade': blade(m)
    ob=make(name,m); part=name.rsplit('_',1)[-1] in('body','head','leg','wing'); plane.hide_render=part or name in('sail','blade') or name.endswith('_wheel')
    bpy.ops.object.select_all(action='DESELECT'); ob.select_set(True); bpy.context.view_layer.objects.active=ob
    bpy.ops.object.bake(type='AO'); ob.hide_render=True
    me=ob.data; n=len(me.vertices); a=np.zeros(n*4,np.float32); me.color_attributes['AO'].data.foreach_get('color',a); a=np.clip(a.reshape(-1,4)[:,0],0,1)
    u=np.array(m.u); isw=np.abs(u[:,1]-(1-(WIN+.5)/8))<.01; aa=np.where(isw,u[:,0],np.clip(.12+a*.95,.2,1))
    me.color_attributes.remove(me.color_attributes['AO'])
    c=me.color_attributes.new('Color','FLOAT_COLOR','POINT'); C=np.ones((n,4),np.float32); C[:,:3]=np.clip(np.array(m.c),0,1); c.data.foreach_set('color',C.ravel()); me.color_attributes.active_color=c; me.color_attributes.render_color_index=0
    uv=me.uv_layers.new(name='UVMap'); li=np.zeros(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',li); uv.data.foreach_set('uv',np.stack([aa[li],u[li,1]],1).astype(np.float32).ravel())
    g='old' if part or name.startswith(('old','road_old')) or name in('cart','sail','person_old') else 'new' if name.startswith(('new','road_new')) or name in('car','van','bus','blade','person') else 'common'
    if NAT: g=NAT+('-old' if '_old_' in name else '-new')
    groups[g].append(ob); k=sum(len(p.vertices)-2 for p in me.polygons); tris+=k
    if 'road' not in name and not part: info[name]={'size':b.size,'tris':k,'h':round(max(x[2]+x[5] for x in b.b),2),'spin':b.spin,'b':[[round(q,3) if isinstance(q,float) else q for q in x] for x in b.b]}
    print(name,len(b.b),'bricks',k,'tris',f'{time.time()-t0:.0f}s',flush=True)
print('total tris',tris)
for g,obs in groups.items():
    if not obs or only: continue
    bpy.ops.object.select_all(action='DESELECT')
    for o in obs: o.select_set(True)
    bpy.ops.export_scene.gltf(filepath=f'../raw_{g}.glb',export_format='GLB',use_selection=True,export_yup=True,export_apply=False,export_materials='NONE',export_vertex_color='ACTIVE',export_active_vertex_color_when_no_material=True,export_animations=False,export_normals=True,export_texcoords=True)
if NAT and not only:
    for g in groups: json.dump({'colors':COL,'t':{k:v for k,v in info.items() if ('_old_' in k)==g.endswith('old')}},open(f'../info_{g}.json','w'),separators=(',',':'))
elif not only:
    import base64
    json.dump({'colors':COL,'t':info,'a':A},open('../web/models/bricks-2.json','w'),separators=(',',':'))
    for g in groups: json.dump({'glb':base64.b64encode(open(f'../raw_{g}.glb','rb').read()).decode()},open(f'../web/models/{g}-2.json','w'))

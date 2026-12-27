import bpy,json,math,sys,random,time
a=sys.argv[sys.argv.index('--')+1:]; K,MODE,VIEW,OUTF=a[0],a[1],a[2],a[3]; RW=int(a[4]); SPP=int(a[5])
NIGHT=MODE=='dem'
import os
OFF=os.environ.get('OFF')
RH=int(a[6])
DC=1
G=json.load(open('geo_dc2.json' if DC else '../work/geo_ey.json'))[K]; meta=G['meta']; gr=G['groups']
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
def lin(h,m=1):
    v=[int(h[i:i+2],16)/255 for i in(1,3,5)]; return tuple(m*(c/12.92 if c<=.04045 else((c+.055)/1.055)**2.4) for c in v)+(1,)
def mat(n,col,rough=.5,metal=0,spec=.5,coat=0,emit=None,cam=0,light=0,bump=0,bscale=200):
    m=bpy.data.materials.new(n); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=lin(col) if isinstance(col,str) else col
    b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal; b.inputs['Specular IOR Level'].default_value=spec; b.inputs['Coat Weight'].default_value=coat; b.inputs['Coat Roughness'].default_value=.08
    if emit:
        b.inputs['Emission Color'].default_value=emit
        lp=nt.nodes.new('ShaderNodeLightPath'); mx=nt.nodes.new('ShaderNodeMix'); mx.inputs[2].default_value=light; mx.inputs[3].default_value=cam
        nt.links.new(lp.outputs['Is Camera Ray'],mx.inputs[0]); nt.links.new(mx.outputs[0],b.inputs['Emission Strength'])
    if bump:
        nz=nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=bscale; nz.inputs['Detail'].default_value=6
        tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'],nz.inputs['Vector'])
        bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.004
        nt.links.new(nz.outputs['Fac'],bp.inputs['Height']); nt.links.new(bp.outputs['Normal'],b.inputs['Normal'])
    return m
def add(o,m): sc.collection.objects.link(o); o.data.materials.append(m); return o
ZB=2.78  # day bien
YF=-.09  # mat nen alu
def shape(name,polys,z0,z1,m,bev=0.0):
    """polys: vong diem mm (goc tren trai bien). dun tu mat nen ra phia nguoi xem"""
    cu=bpy.data.curves.new(name,'CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'
    for P in polys:
        Q=[p for i,p in enumerate(P) if i==0 or (abs(p[0]-P[i-1][0])+abs(p[1]-P[i-1][1]))>1e-3]
        if abs(Q[0][0]-Q[-1][0])+abs(Q[0][1]-Q[-1][1])<1e-3: Q=Q[:-1]
        s=cu.splines.new('POLY'); s.points.add(len(Q)-1); s.use_cyclic_u=True
        for i,p in enumerate(Q): s.points[i].co=((p[0]-2500)/1000,(600-p[1])/1000,0,1)
    t=(z1-z0)/1000; b=bev/1000
    cu.extrude=t/2-b; cu.bevel_depth=b; cu.bevel_resolution=1; cu.offset=-b
    o=bpy.data.objects.new(name,cu); o.rotation_euler=(math.pi/2,0,0); o.location=(0,YF-(z0+z1)/2000,ZB); return add(o,m)
def box(x0,x1,y0,y1,z0,z1,m,bev=0):
    me=bpy.data.meshes.new('b'); v=[(x,y,z) for x in(x0,x1) for y in(y0,y1) for z in(z0,z1)]
    me.from_pydata(v,[],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]); o=add(bpy.data.objects.new('b',me),m)
    if bev: q=o.modifiers.new('b','BEVEL'); q.width=bev; q.segments=3
    return o

from mathutils import Vector
WARM=(1,.70,.38,1); GX=json.load(open('geo_xe2.json')); T2=os.environ['XE']; B_=T2=='B'
on=NIGHT and not OFF
Mx=mat('than','#1C1D20' if B_ else '#1F7FA6',.38,0,.5,.3); Mkem=mat('kem','#FFF6E6',.5); Mgo=mat('go','#9A6233',.45,bump=.25,bscale=25); Mgo2=mat('go2','#6E4323',.5,bump=.25,bscale=25)
Mth=mat('thau','#E46A17',.35,.1) if B_ else mat('thau','#F7F1E4',.35,.05); Mden=mat('den','#1F1D1B',.45,.4); Minox=mat('inox','#C9CBCC',.2,.95); Mlop=mat('lop','#1B1B1B',.8); Mtr=mat('trang','#F4F1EA',.35); Mcf=mat('cf','#3A2012',.6); Mkr=mat('kraft','#C79B66',.8); Mdo=mat('do','#E46A17' if B_ else '#F2B632',.45)
Mchu=mat('chu','#FFF8EA',.2,emit=(1,.93,.80,1),cam=1.0,light=3.2) if on else mat('chu','#F3EEE2',.2)
Mled=mat('led','#FFE2B0',.4,emit=WARM,cam=1.25,light=8) if on else mat('led','#F2E6CC',.4)
Mbong=mat('bong','#FFFFFF',.4,emit=(1,.78,.48,1),cam=1.4,light=9) if on else mat('bong','#F7F1E2',.2)
def cyl(p,r1,r2,h,m,rot=(0,0,0),v=48,bev=0):
    bpy.ops.mesh.primitive_cone_add(vertices=v,radius1=r1,radius2=r2,depth=h,location=p,rotation=rot); o=bpy.context.object; o.data.materials.append(m); bpy.ops.object.shade_smooth_by_angle()
    if bev: q=o.modifiers.new('b','BEVEL'); q.width=bev; q.segments=3; q.limit_method='ANGLE'
    return o
def tor(p,R,r,m,rot): bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,location=p,rotation=rot,major_segments=64,minor_segments=16); o=bpy.context.object; o.data.materials.append(m); bpy.ops.object.shade_smooth()
def sph(p,r,m,s=(1,1,1)): bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=p,segments=32,ring_count=16); o=bpy.context.object; o.scale=s; o.data.materials.append(m); bpy.ops.object.shade_smooth()
def poly(v,m,th=0):
    me=bpy.data.meshes.new('p'); me.from_pydata(v,[],[tuple(range(len(v)))]); o=add(bpy.data.objects.new('p',me),m)
    if th: q=o.modifiers.new('s','SOLIDIFY'); q.thickness=th
    return o
def chu(k,zb,y,d,m,sc_=1,xc=0):
    global ZB,YF
    ZB,YF=zb-.6*0,y
    for P in GX[k]:
        Q=[[[2500+(p[0]-2500)*sc_+xc*1000,600+p[1]*sc_] for p in r] for r in P]; shape('t',Q,0,d*.86,Mhong_); shape('t',Q,d*.86,d,m,.6)
Mhong_=mat('hong_','#E9DFC8',.5)
rad=math.radians
# --- than xe: rong 1.9, sau .75
B0,B1=.34,1.02; X=.95; F,Bk=-.38,.38
box(-X,X,F,Bk,B0,B1,Mx,.012)
for z in(B0+.045,B1-.045): box(-X-.006,X+.006,F-.010,F+.01,z-.012,z+.012,Mth,.003)
for x in(-X+.05,X-.05): box(x-.012,x+.012,F-.010,F+.01,B0+.045,B1-.045,Mth,.003)
box(-X-.05,X+.05,F-.09,Bk+.05,B1,B1+.05,Mgo,.01)
box(-X+.03,X-.03,F-.075,F-.06,B1-.018,B1-.004,Mled)
if B_:
    for i in range(9): box(-X+.07,X-.07,F-.022,F+.005,B0+.058+i*.064,B0+.112+i*.064,Mgo,.004)
chu(T2+'2',B0+.19,F-(.022 if B_ else 0),24,Mchu,1.9 if B_ else 1.75)
# banh xe
for sx in(-.62,.62):
    for y in(F-.035,Bk+.035):
        tor((sx,y,.235),.20,.032,Mlop,(rad(90),0,0)); tor((sx,y,.235),.165,.010,Mth,(rad(90),0,0)); cyl((sx,y,.235),.035,.035,.08,Mth,(rad(90),0,0))
        for k in range(10):
            a_=k*math.pi/5; o=cyl((sx+.085*math.cos(a_),y,.235+.085*math.sin(a_)),.006,.006,.165,Mth,(0,rad(90)-a_,0),12)
box(-X+.05,X-.05,F+.05,Bk-.05,.27,B0,Mden)
# tay day
for y in(-.25,.25): cyl((X+.14,y,.93),.014,.014,.30,Mth,(0,rad(90),0),24)
cyl((X+.29,0,.93),.020,.020,.56,Mgo2,(rad(90),0,0),24)
# cot + mai
R0=2.12
for x in(-X+.03,X-.03):
    for y in(F+.03,Bk-.03): box(x-.02,x+.02,y-.02,y+.02,B1+.05,R0,Mgo2,.004)
box(-X-.08,X+.08,F-.08,Bk+.08,R0,R0+.05,Mgo2,.008)
# bang hieu mai
box(-X-.02,X+.02,F-.06,F+.06,R0+.05,R0+.52,Mx,.01)
for a_,b_,c_,d_ in((-X-.03,X+.03,R0+.05,R0+.075),(-X-.03,X+.03,R0+.495,R0+.52),(-X-.03,-X-.005,R0+.05,R0+.52),(X+.005,X+.03,R0+.05,R0+.52)): box(a_,b_,F-.085,F-.05,c_,d_,Mth,.004)
chu(T2+'1',R0+.135,F-.06,32,Mchu,1.06)
# mai hien soc
n=12
if not B_:
  for i in range(n):
      x0=-X-.06+i*(2*X+.12)/n; x1=x0+(2*X+.12)/n; m=Mkem if i%2 else Mx; y0,y1=F-.08,F-.46; z0,z1=R0+.02,R0-.17
      poly([(x0,y0,z0),(x1,y0,z0),(x1,y1,z1),(x0,y1,z1)],m,.006)
      q=[(x0,y1,z1)]+[(x0+(x1-x0)*(.5-.5*math.cos(math.pi*t/10)),y1,z1-.045-.045*math.sin(math.pi*t/10)) for t in range(11)]+[(x1,y1,z1)]; poly(q,m,.006)
else:
  box(-X-.08,X+.08,F-.42,F-.07,R0+.004,R0+.046,Mgo2,.008); box(-X-.05,X+.05,F-.41,F-.395,R0-.008,R0+.003,Mled)
  for i in range(16): box(-X-.05+i*.13,-X-.02+i*.13,F-.40,F-.09,R0-.03,R0+.003,Mgo,.003)
# day bong
for i in range(7):
    x=-.81+i*.27; z=1.86-.05*(1-((i-3)/3)**2); cyl((x,F-.02,(z+R0)/2+.03),.004,.004,R0-z-.02,Mden,v=8); cyl((x,F-.02,z+.055),.018,.018,.04,Mden,v=20); sph((x,F-.02,z),.040,Mbong)
# ke sau
box(-X+.05,X-.05,Bk-.16,Bk-.02,1.50,1.525,Mgo,.004); box(-X+.05,X-.05,Bk-.02,Bk-.01,B1+.05,1.95,Mgo2)
random.seed(3)
for i in range(11):
    x=-.80+i*.16; h=random.choice((.16,.20,.18)); m=(Mcf,Mkr,Mtr,Mdo)[i%4]
    if i%3==0: box(x-.05,x+.05,Bk-.13,Bk-.05,1.526,1.526+h,Mkr,.008); box(x-.035,x+.035,Bk-.133,Bk-.13,1.57,1.63,Mx)
    else: cyl((x,Bk-.09,1.526+h*.4),.036,.036,h*.8,m,bev=.006); cyl((x,Bk-.09,1.526+h*.86),.028,.028,h*.12,Mth)
T_=B1+.05
# may pha
Q=(-.42,.02)
box(Q[0]-.27,Q[0]+.27,Q[1]-.17,Q[1]+.21,T_+.03,T_+.10,Minox,.012); box(Q[0]-.27,Q[0]+.27,Q[1]+.02,Q[1]+.21,T_+.10,T_+.34,Minox,.015); box(Q[0]-.28,Q[0]+.28,Q[1]-.17,Q[1]+.21,T_+.32,T_+.44,Mdo,.025); box(Q[0]-.24,Q[0]+.24,Q[1]-.16,Q[1]+.0,T_+.10,T_+.108,Mden)
for x in(-.13,.13): cyl((Q[0]+x,Q[1]-.10,T_+.295),.036,.036,.05,Minox,bev=.004); cyl((Q[0]+x,Q[1]-.10,T_+.26),.040,.036,.03,Mden); cyl((Q[0]+x,Q[1]-.21,T_+.262),.013,.016,.16,Mden,(rad(90),0,0),20); cyl((Q[0]+x,Q[1]-.10,T_+.142),.026,.034,.066,Mtr)
for x in(-.2,-.07,.07,.2): cyl((Q[0]+x,Q[1]-.172,T_+.38),.014,.014,.012,Mth,(rad(90),0,0),20)
for i in range(4):
    for k in range(2): cyl((Q[0]-.18+.12*i,Q[1]+.02+.1*k,T_+.475),.026,.034,.06,Mtr)
# may xay
G_=(.03,.05); cyl((G_[0],G_[1],T_+.10),.065,.06,.20,Mden,bev=.01); cyl((G_[0],G_[1],T_+.28),.045,.085,.16,Mcf); cyl((G_[0],G_[1],T_+.37),.088,.088,.02,Mden)
# ly giay + ly mang di
def ly(x,y,m=Mtr,s=1): cyl((x,y,T_+.065*s),.030*s,.041*s,.13*s,m); cyl((x,y,T_+.135*s),.044*s,.042*s,.014*s,Mden); cyl((x,y,T_+.068*s),.0365*s,.0395*s,.055*s,Mkr)
for x,y in((.22,-.30),(.34,-.24),(.46,-.31)): ly(x,y,s=1.25)
for x,h in((.62,9),(.74,7)):
    for i in range(h): cyl((x,-.05,T_+.05+i*.024),.041,.030,.10,Mtr)
for x in(.20,.36,.52): cyl((x,.18,T_+.09),.06,.06,.18,Mcf,bev=.01); cyl((x,.18,T_+.19),.062,.062,.025,Mgo)
for x in(-.78,-.70): cyl((x,-.28,T_+.075),.034,.034,.15,Mdo if x<-.75 else Mcf,bev=.004); cyl((x,-.28,T_+.165),.014,.012,.04,Mtr)
# tuong, via he, cay
Mw=mat('tuong',('#A9ACAE' if not NIGHT else '#8A8D90') if B_ else ('#EBC9B0' if not NIGHT else '#B99A84'),.9,bump=.5,bscale=60); Mst=mat('da','#8E8880',.7,bump=.25,bscale=30)
box(-7,7,1.75,1.9,0,6,Mw); box(-7,7,1.70,1.75,0,.28,Mst)
mg=bpy.data.materials.new('he'); mg.use_nodes=True; nt=mg.node_tree; b=nt.nodes['Principled BSDF']; br=nt.nodes.new('ShaderNodeTexBrick'); tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'],br.inputs['Vector'])
br.offset=0; br.inputs['Scale'].default_value=1; br.inputs['Brick Width'].default_value=.6; br.inputs['Row Height'].default_value=.6; br.inputs['Mortar Size'].default_value=.006; br.inputs['Color1'].default_value=lin('#99948C'); br.inputs['Color2'].default_value=lin('#8F8A83'); br.inputs['Mortar'].default_value=lin('#5D5A55'); nt.links.new(br.outputs['Color'],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.6
me=bpy.data.meshes.new('he'); me.from_pydata([(-14,-14,0),(14,-14,0),(14,1.8,0),(-14,1.8,0)],[],[(0,1,2,3)]); add(bpy.data.objects.new('he',me),mg)
random.seed(4); Mc=mat('chau','#3A3532',.6); Mla=[mat('la%d'%i,c,.55) for i,c in enumerate(('#3E5B2E','#4C6E38','#334E28'))]
for cx,cy,rr in((-1.75,.75,.36),(1.95,.85,.40)):
    cyl((cx,cy,.25),.17,.23,.5,Mc); V=[];FF=[]
    for i in range(5200):
        u=random.uniform(-1,1);t=random.uniform(0,2*math.pi);r=rr*random.uniform(.7,1.05);s=math.sqrt(1-u*u);n_=(s*math.cos(t),s*math.sin(t),u);c=(cx+r*n_[0],cy+r*n_[1],.92+1.25*r*n_[2])
        q=Vector([random.gauss(0,1) for _ in range(3)]); q=(q-.6*q.dot(Vector(n_))*Vector(n_)).normalized(); w=Vector(n_).cross(q); k=len(V); c=Vector(c); V+=[tuple(c-.042*q),tuple(c+.015*w),tuple(c+.042*q),tuple(c-.015*w)]; FF.append((k,k+1,k+2,k+3))
    me=bpy.data.meshes.new('la');me.from_pydata(V,[],FF);o=bpy.data.objects.new('la',me);sc.collection.objects.link(o)
    for m_ in Mla: me.materials.append(m_)
    for p in me.polygons: p.material_index=random.randrange(3)
    sph((cx,cy,.92),rr*.8,Mla[2],(1,1,1.2))
W=sc.world=bpy.data.worlds.new('w'); W.use_nodes=True; bg=W.node_tree.nodes['Background']
def sun(e,rot,ang,col):
    l=bpy.data.lights.new('s','SUN'); l.energy=e; l.angle=ang; l.color=col; o=bpy.data.objects.new('s',l); o.rotation_euler=rot; sc.collection.objects.link(o)
def area(loc,size,e,col,rot=(0,0,0),sy=None):
    l=bpy.data.lights.new('a','AREA'); l.energy=e; l.color=col; l.size=size
    if sy: l.shape='RECTANGLE'; l.size_y=sy
    o=bpy.data.objects.new('a',l); o.location=loc; o.rotation_euler=rot; sc.collection.objects.link(o); return o

if NIGHT:
    bg.inputs[0].default_value=(.20,.23,.34,1); bg.inputs[1].default_value=.20; area((-4,-5,5),1.5,150,(1,.80,.58),(rad(52),0,rad(-38)))
    if on: area((0,-.05,R0-.02),1.7,16,(1,.80,.55),sy=.5); area((0,F-.30,R0-.20),1.7,7,(1,.80,.55),sy=.25)
else: bg.inputs[0].default_value=(.90,.94,1,1); bg.inputs[1].default_value=.75; sun(2.9,(rad(47),0,rad(-34)),rad(1.5),(1,.94,.84)); area((0,-.05,R0-.02),1.7,14,(1,.92,.8),sy=.5)
# tam phan chieu (chi thay trong phan xa): tao vet bong tren mica; alu nham nen chi anh mo
def card(xc,w,e,ztop=9,zbot=-3,sl=.42,y=-9.2):
    m=bpy.data.materials.new('card'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); o_=nt.nodes.new('ShaderNodeOutputMaterial'); em=nt.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value=(1,.98,.95,1); em.inputs[1].default_value=e; nt.links.new(em.outputs[0],o_.inputs[0])
    f=lambda z:xc+sl*(z-3.1); me=bpy.data.meshes.new('card'); me.from_pydata([(f(zbot)-w/2,y,zbot),(f(zbot)+w/2,y,zbot),(f(ztop)+w/2,y,ztop),(f(ztop)-w/2,y,ztop)],[],[(0,1,2,3)])
    o=bpy.data.objects.new('card',me); sc.collection.objects.link(o); me.materials.append(m)
    o.visible_camera=False; o.visible_diffuse=False; o.visible_shadow=False; o.visible_transmission=False; o.visible_volume_scatter=False

E=1.2 if NIGHT else 3
for x in(-5,-1.6,1.8,5): card(x,.9,E)
CAMS={'truoc':((-.9,-5.2,1.35),(0,0,1.36),34.5),'nghieng':((-3.1,-4.3,1.65),(.02,0,1.36),36),'quay':((.95,-2.15,1.75),(-.12,-.05,1.50),38),'bienxe':((-1.5,-2.0,1.75),(-.05,-.42,2.30),40),'phai':((2.7,-4.5,1.3),(.05,0,1.36),36)}
cd=bpy.data.cameras.new('c'); cam=bpy.data.objects.new('c',cd); sc.collection.objects.link(cam); sc.camera=cam; r=sc.render
l_,t_,f_=CAMS[VIEW]; cam.location=l_; cam.rotation_euler=(Vector(t_)-cam.location).to_track_quat('-Z','Y').to_euler(); cd.lens=f_; r.resolution_x=RW; r.resolution_y=RH
sc.render.engine='CYCLES'; c=sc.cycles; c.device='CPU'; c.samples=SPP; c.use_adaptive_sampling=True; c.adaptive_threshold=.03; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=5; c.transparent_max_bounces=8; c.sample_clamp_indirect=4; c.caustics_reflective=False; c.caustics_refractive=False
sc.view_settings.view_transform='Standard'; sc.view_settings.exposure=0
r.image_settings.file_format='OPEN_EXR'; r.image_settings.color_depth='16'; r.filepath=OUTF; r.use_persistent_data=False
t=time.time(); bpy.ops.render.render(write_still=True); print('RENDER',K,MODE,VIEW,round(time.time()-t,1),'s')

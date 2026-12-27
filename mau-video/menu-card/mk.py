import bpy,json,math,sys,random,time
a=sys.argv[sys.argv.index('--')+1:]; K,MODE,VIEW,OUTF=a[0],a[1],a[2],a[3]; RW=int(a[4]); SPP=int(a[5])
NIGHT=MODE=='dem'
import os
OFF=os.environ.get('OFF')
RH=int(a[6])
DC=VIEW.startswith('dc')
G=json.load(open('geo_dc2.json' if DC else 'geo_ey2.json'))[K]; meta=G['meta']; gr=G['groups']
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
W=sc.world=bpy.data.worlds.new('w'); W.use_nodes=True; bg=W.node_tree.nodes['Background']
def sun(e,rot,ang,col):
    l=bpy.data.lights.new('s','SUN'); l.energy=e; l.angle=ang; l.color=col; o=bpy.data.objects.new('s',l); o.rotation_euler=rot; sc.collection.objects.link(o)
def area(loc,size,e,col,rot=(0,0,0),sy=None):
    l=bpy.data.lights.new('a','AREA'); l.energy=e; l.color=col; l.size=size
    if sy: l.shape='RECTANGLE'; l.size_y=sy
    o=bpy.data.objects.new('a',l); o.location=loc; o.rotation_euler=rot; sc.collection.objects.link(o); return o
def cyl(p,r1,r2,h,m,rot=(0,0,0),v=48,bev=0):
    bpy.ops.mesh.primitive_cone_add(vertices=v,radius1=r1,radius2=r2,depth=h,location=p,rotation=rot); o=bpy.context.object; o.data.materials.append(m); bpy.ops.object.shade_smooth_by_angle()
    if bev: q=o.modifiers.new('b','BEVEL'); q.width=bev; q.segments=3; q.limit_method='ANGLE'
    return o
def tor(p,R,r,m,rot): bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,location=p,rotation=rot,major_segments=64,minor_segments=16); o=bpy.context.object; o.data.materials.append(m); bpy.ops.object.shade_smooth()
def sph(p,r,m,s=(1,1,1)): bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=p,segments=32,ring_count=16); o=bpy.context.object; o.scale=s; o.data.materials.append(m); bpy.ops.object.shade_smooth()

from mathutils import Vector
rad=math.radians
def tex(n,f,ro=.45,em=0):
    m=bpy.data.materials.new(n); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(os.getcwd()+'/tx/'+f); t.interpolation='Cubic'; nt.links.new(t.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=ro; b.inputs['Specular IOR Level'].default_value=.25
    if em: nt.links.new(t.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=em
    return m
def to(f,w,h,loc,rot,m=None,day=.004,canh='#FFFFFF'):
    """tam phang w x h, tam o loc, mat quay ve +Z truoc khi xoay"""
    me=bpy.data.meshes.new(f); me.from_pydata([(-w/2,-h/2,0),(w/2,-h/2,0),(w/2,h/2,0),(-w/2,h/2,0)],[],[(0,1,2,3)]); uv=me.uv_layers.new(); [setattr(uv.data[i],'uv',v) for i,v in enumerate([(0,0),(1,0),(1,1),(0,1)])]
    o=add(bpy.data.objects.new(f,me),m or tex(f,f,em=EM)); o.location=loc; o.rotation_euler=rot
    b=box(-w/2,w/2,-h/2,h/2,-day,-.0006,mat('c'+f,canh,.6)); b.location=loc; b.rotation_euler=rot; return o
def khungvien(w,h,t,loc,rot,m,d=.03):
    for a in((-w/2-t,w/2+t,h/2,h/2+t),(-w/2-t,w/2+t,-h/2-t,-h/2),(-w/2-t,-w/2,-h/2,h/2),(w/2,w/2+t,-h/2,h/2)): b=box(*a,-d,.012,m,.003); b.location=loc; b.rotation_euler=rot
def cay(cx,cy,z0,rr,sd=4):
    random.seed(sd); Mc=mat('chau','#E9E2D6',.6); Ml=[mat('la%d'%i,c,.5) for i,c in enumerate(('#3E5B2E','#4C6E38','#334E28'))]; cyl((cx,cy,z0+.19*rr/.36),.16*rr/.36,.2*rr/.36,.38*rr/.36,Mc); V=[];FF=[]; zc=z0+.75*rr/.36
    for i in range(4200):
        u=random.uniform(-1,1);t=random.uniform(0,2*math.pi);r=rr*random.uniform(.6,1.08);q_=math.sqrt(1-u*u);n=Vector((q_*math.cos(t),q_*math.sin(t),u)); c=Vector((cx,cy,zc))+Vector((n.x*r,n.y*r,1.2*n.z*r)); q=Vector([random.gauss(0,1) for _ in range(3)]); q=(q-.6*q.dot(n)*n).normalized(); w=n.cross(q); k=len(V); L=.12*rr; V+=[tuple(c-L*q),tuple(c+.36*L*w),tuple(c+L*q),tuple(c-.36*L*w)]; FF.append((k,k+1,k+2,k+3))
    me=bpy.data.meshes.new('la');me.from_pydata(V,[],FF);o=bpy.data.objects.new('la',me);sc.collection.objects.link(o); [me.materials.append(m) for m in Ml]
    for p in me.polygons: p.material_index=random.randrange(3)
    sph((cx,cy,zc),rr*.7,Ml[2],(1,1,1.2))
EM=.10; Mgo=mat('go','#9A6233',.45,bump=.25,bscale=25); Mgold=mat('gold','#C9973F',.28,.8); Mden=mat('den','#1F1D1B',.45,.3); Mtr=mat('tr','#F6F2EA',.5)
bg.inputs[0].default_value=(1,.97,.93,1); bg.inputs[1].default_value=.62
R90=(rad(90),0,0)
if VIEW in('quan','quan2'):
    Mw=mat('w','#2F6B5E',.85,bump=.4,bscale=60); box(-4,4,.0,.1,0,4,Mw); box(-4,4,-.02,0,0,1.12,Mgo)
    to('mk.png',.70,1.0,(0,-.035,1.76),R90); khungvien(.70,1.0,.022,(0,-.035,1.76),R90,Mden)
    box(-3,3,-.75,-.12,0,1.0,Mgo); box(-3,3,-.80,-.08,1.0,1.045,Mtr,.008)
    Mb=mat('b','#fff8e8',.4,emit=(1,.8,.5,1),cam=1.3,light=5)
    for x in(-.62,.62): sph((x,-.30,2.24),.055,Mb); box(x-.003,x+.003,-.303,-.297,2.29,4,Mden)
    for i,(x,c) in enumerate(((-.42,'#F08A1C'),(-.27,'#D9304A'),(-.12,'#8CC63E'),(.10,'#F7C21E'),(.26,'#8E3BA6'),(.42,'#F2643C'))): cyl((x,-.5,1.125),.036,.046,.16,mat('n%d'%i,c,.12,0,.7,.6)); cyl((x,-.5,1.21),.047,.047,.012,Mtr); cyl((x+.012,-.5,1.26),.005,.005,.13,mat('oh%d'%i,'#FFFFFF',.4),(rad(8),rad(10),0),12)
    for x,c in((-.52,'#F08A1C'),(.0,'#F7A51E'),(.53,'#7DB52E')): sph((x,-.6,1.09),.045,mat('q'+c,c,.45))
    area((-1.6,-2.4,3.2),1.6,58,(1,.93,.84),(rad(48),0,rad(-32))); area((0,-.6,3.0),1.2,16,(1,.9,.75))
    C_=((-.42,-2.7,1.70),(0,0,1.74),46) if VIEW=='quan' else ((.62,-2.3,1.5),(.0,0,1.76),44)
elif VIEW in('sanh','sanh2'):
    Mw=mat('w','#E7CFC0',.9,bump=.35,bscale=60); box(-5,5,.9,1.0,0,5,Mw); box(-5,5,.87,.9,0,.16,Mtr); box(-6,6,-7,1,-.05,0,mat('san','#C9B49A',.25,bump=.1,bscale=8))
    t=rad(83); r_=(t,0,0); c=(0,0,1.10); to('ks.png',1.0,1.4125,c,r_); khungvien(1.0,1.4125,.04,c,r_,Mgold,.03)
    for x in(-.42,.42): box(x-.02,x+.02,-.12,-.08,0,.42,Mgold,.004); box(x-.018,x+.018,-.10,.42,0,.03,Mgold,.004)
    cay(-.98,.42,0,.36); cay(1.02,.5,0,.40,7)
    area((-2.4,-3.0,3.4),1.8,150,(1,.94,.86),(rad(50),0,rad(-36))); area((1.5,-1,3.6),1.5,40,(1,.9,.78))
    C_=((-.62,-3.9,1.35),(0,0,1.06),48) if VIEW=='sanh' else ((.95,-3.7,1.15),(0,0,1.06),48)
elif VIEW=='ban':
    box(-2,2,-1.5,1.2,-.05,0,Mgo); box(-3,3,1.6,1.7,-1,3,mat('w','#D8BFA9',.9))
    t=rad(76); r_=(t,0,rad(-4)); c=(0,0,.156); to('oh.png',.21,.297,c,r_,day=.001); 
    box(-.115,.115,-.055,.055,0,.008,mat('mi','#EDEDED',.1,0,.7))
    Mk=mat('khan','#FBF7F0',.95,bump=.8,bscale=300)
    for x,y,z in((-.165,.10,.032),(-.165,.165,.032),(-.165,.132,.085)): cyl((x,y,z),.032,.032,.15,Mk,(0,rad(90),0),bev=.008)
    for i,(x,y,cc) in enumerate(((.135,.02,'#C8385A'),(.165,.06,'#E9A7A0'),(.13,.10,'#7C1F35'),(.172,-.02,'#D9B08C'))): cyl((x,y,.018),.013,.013,.036,mat('s%d'%i,cc,.1,0,.8,.8),bev=.003); cyl((x,y,.054),.006,.007,.036,Mden)
    cyl((-.14,-.03,.02),.026,.026,.04,mat('nen_','#F3E7D2',.4),bev=.004); sph((-.14,-.03,.056),.006,mat('lua','#FFFFFF',.4,emit=(1,.7,.3,1),cam=2,light=8),(1,1,2))
    cay(.30,.42,0,.13); cay(-.32,.5,0,.15,8)
    area((-.7,-.8,1.1),.6,9,(1,.94,.86),(rad(45),0,rad(-40))); C_=((-.10,-.86,.27),(0,0,.146),53)
else:
    Md=mat('da','#23262B' if VIEW=='days' else '#D9C6AE',.35 if VIEW=='days' else .55,bump=.12,bscale=6); box(-6,6,-6,6,-.05,0,Md)
    def the(f,x,y,g,z): to(f,.90,.54,(x,y,z),(0,0,rad(g)),day=.008)
    if VIEW=='days':
        for i,(x,y,g) in enumerate(((-.16,.86,7),(.17,.47,-6),(-.17,.05,5),(.17,-.37,-6),(-.10,-.80,4))): the(f'd{i+1}.png',x,y,g,.012+.013*i)
        area((-2,-2,3),1.4,120,(1,.95,.88),(rad(40),0,rad(-45))); C_=((0,-1.35,3.3),(0,-.07,0),33)
    else:
        the('c1.png',-.03,.36,2.5,.012); the('c2.png',.035,.122,-2.5,.026); cay(.72,.95,0,.26); sph((-.62,-.62,.10),.10,mat('da2','#4A4A4D',.6),(1,.8,.55)); sph((-.45,-.70,.07),.075,mat('da3','#6B6864',.6),(1,.8,.55))
        area((-2,-2,3),1.4,105,(1,.95,.88),(rad(40),0,rad(-45))); C_=((0,-1.05,2.5),(0,.20,0),45) if VIEW=='card' else ((-.62,-.85,1.45),(.0,.20,0),38)
cd=bpy.data.cameras.new('c'); cam=bpy.data.objects.new('c',cd); sc.collection.objects.link(cam); sc.camera=cam; r=sc.render
l_,t_,f_=C_; cam.location=l_; cam.rotation_euler=(Vector(t_)-cam.location).to_track_quat('-Z','Y').to_euler(); cd.lens=f_; r.resolution_x=RW; r.resolution_y=RH
sc.render.engine='CYCLES'; c=sc.cycles; c.device='CPU'; c.samples=SPP; c.use_adaptive_sampling=True; c.adaptive_threshold=.03; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=5; c.transparent_max_bounces=8; c.sample_clamp_indirect=4; c.caustics_reflective=False; c.caustics_refractive=False
sc.view_settings.view_transform='Standard'; sc.view_settings.exposure=0
r.image_settings.file_format='OPEN_EXR'; r.image_settings.color_depth='16'; r.filepath=OUTF; r.use_persistent_data=False
t=time.time(); bpy.ops.render.render(write_still=True); print('RENDER',K,MODE,VIEW,round(time.time()-t,1),'s')

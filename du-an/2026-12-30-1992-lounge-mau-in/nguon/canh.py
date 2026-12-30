"""Canh nen mau in 1992 Lounge: tuong kem, ban da, la dua, ly cocktail xanh, ly vang. 1 don vi = 100 don vi ban ve (ban rong 1000)."""
import bpy,math,random,sys,time,os
from mathutils import Vector,Matrix
a=sys.argv[sys.argv.index('--')+1:]; OUT,RW,SPP=a[0],int(a[1]),int(a[2]); VUNG=[float(v) for v in a[3].split(',')] if len(a)>3 else None   # vung ve: x0,y0,x1,y1 theo ban ve
HD=os.path.dirname(os.path.abspath(__file__)); bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; random.seed(4); TH=math.radians(8)
def lin(h): return tuple((c/12.92 if c<=.04045 else((c+.055)/1.055)**2.4) for c in(int(h[i:i+2],16)/255 for i in(1,3,5)))+(1,)
def mat(n,c='#FFFFFF',r=.5,tr=0,ior=1.5,sss=0):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=lin(c); b.inputs['Roughness'].default_value=r; b.inputs['Transmission Weight'].default_value=tr; b.inputs['IOR'].default_value=ior
    if sss: b.inputs['Subsurface Weight'].default_value=sss; b.inputs['Subsurface Radius'].default_value=(.1,.2,.05); b.inputs['Subsurface Scale'].default_value=.3
    return m
def ob(n,v,f,m,sm=False):
    me=bpy.data.meshes.new(n); me.from_pydata(v,[],f); o=bpy.data.objects.new(n,me); sc.collection.objects.link(o); me.materials.append(m)
    if sm:
        for p in me.polygons: p.use_smooth=True
    return o
def muot(P,k=6):   # lam muot duong bien
    P=[Vector((p[0],p[1])) for p in P]; Q=[P[0]]+P+[P[-1]]; o=[]
    for i in range(1,len(Q)-2):
        for t in range(k):
            t/=k; p0,p1,p2,p3=Q[i-1:i+3]; o.append(.5*((2*p1)+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t**3))
    return [(max(p.x,0),p.y) for p in o+[P[-1]]]
def tien(n,prof,m,x,seg=200):
    vs=[(x+r*math.cos(2*math.pi*i/seg),r*math.sin(2*math.pi*i/seg),z) for i in range(seg) for r,z in prof]; k=len(prof); fs=[(i*k+q,(i+1)%seg*k+q,(i+1)%seg*k+q+1,i*k+q+1) for i in range(seg) for q in range(k-1)]
    o=ob(n,vs,fs,m,True); bpy.context.view_layer.objects.active=o; o.select_set(True); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.remove_doubles(threshold=1e-5); bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.object.mode_set(mode='OBJECT'); o.select_set(False); return o
Mk=mat('kinh',r=0,tr=1,ior=1.45); Mx=mat('xanh','#45D6F2',0,1,1.07); Mv=mat('vang','#7A0014',0,1,1.2); Md=mat('da','#D8F6FF',.10,.72,1.31)
b=Mx.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=lin('#1CC6EA'); b.inputs['Emission Strength'].default_value=.24
C,V=-.85,1.26
def bong(m,c):   # bong do cua thuy tinh, nuoc: trong va co mau
    nt=m.node_tree; o=nt.nodes['Material Output']; b=nt.nodes['Principled BSDF']; t=nt.nodes.new('ShaderNodeBsdfTransparent'); t.inputs[0].default_value=lin(c); x=nt.nodes.new('ShaderNodeMixShader'); p=nt.nodes.new('ShaderNodeLightPath'); nt.links.new(p.outputs['Is Shadow Ray'],x.inputs[0]); nt.links.new(b.outputs[0],x.inputs[1]); nt.links.new(t.outputs[0],x.inputs[2]); nt.links.new(x.outputs[0],o.inputs['Surface'])
bong(Mk,'#E4E4E4'); bong(Mx,'#C9EAF1'); bong(Mv,'#DDB4BA'); bong(Md,'#F2FAFC')
# ly cocktail
de=[(0,0),(.70,0),(.785,.012),(.79,.03),(.74,.05),(.45,.085),(.20,.15),(.10,.27),(.068,.5),(.06,.8),(.062,1.1),(.085,1.27)]
ngoai=muot(de,5)+[(.15,1.36),(.30,1.50),(1.21,3.24)]; trong=[(1.222,3.262),(1.205,3.262),(.285,1.545),(.17,1.45),(.08,1.41),(0,1.40)]
tien('lyc',ngoai+trong,Mk,C); LC=2.98; rr=lambda z:.285+(z-1.545)*(1.205-.285)/(3.262-1.545)+.003
tien('nuocc',[(0,1.404),(.08,1.413),(.172,1.452),(.287,1.545)]+[(rr(z),z) for z in(1.8,2.2,2.6,LC-.005)]+[(rr(LC),LC+.012),(rr(LC)-.03,LC),(0,LC)],Mx,C)
for x,y,z,s,r in((-.52,-.1,3.05,.40,(.3,.5,.4)),(-.10,-.20,3.10,.42,(.9,.2,1.0)),(.34,-.18,3.06,.40,(.2,.8,.3)),(.12,.30,3.14,.42,(.5,.4,.9)),(-.36,.38,3.10,.38,(.1,.3,.7)),(.62,.2,3.05,.34,(.7,.6,.2)),(-.15,-.15,2.55,.42,(.4,.9,.2)),(.28,.1,2.45,.38,(.8,.3,.5))):
    bpy.ops.mesh.primitive_cube_add(size=s,location=(C+x,y,z),rotation=r); o=bpy.context.object; q=o.modifiers.new('b','BEVEL'); q.width=s*.12; q.segments=4; q=o.modifiers.new('s','SUBSURF'); q.subdivision_type='SIMPLE'; q.levels=q.render_levels=3; t=bpy.data.textures.new('t','CLOUDS'); t.noise_scale=.2; q=o.modifiers.new('d','DISPLACE'); q.texture=t; q.strength=.045; q.mid_level=.5; o.data.materials.append(Md); bpy.ops.object.shade_smooth()
# ly vang
dv=[(0,0),(.70,0),(.775,.012),(.78,.03),(.72,.05),(.42,.085),(.18,.15),(.09,.28),(.062,.55),(.058,.95),(.064,1.35),(.10,1.55)]
bau=muot([(.10,1.55),(.34,1.66),(.62,1.88),(.82,2.22),(.88,2.62),(.86,3.0),(.79,3.4),(.715,3.80)],8)
tb=muot([(0,1.625),(.16,1.645),(.33,1.70),(.605,1.915),(.798,2.24),(.858,2.62),(.838,3.0),(.770,3.4),(.697,3.80)],8)
tien('lyv',muot(dv,5)[:-1]+bau+[(.706,3.812)]+tb[::-1],Mk,V); LV=2.78
tien('ruou',[(r+.003 if r else 0,z+.003) for r,z in tb if z<LV]+[(.857,LV),(.855,LV+.014),(.825,LV),(0,LV)],Mv,V)
# lat chanh
im=bpy.data.images.load(HD+'/chanh.png'); Mc=mat('chanh','#FFFFFF',.35,0,1.45,.35); nt=Mc.node_tree; t=nt.nodes.new('ShaderNodeTexImage'); t.image=im; nt.links.new(t.outputs[0],nt.nodes['Principled BSDF'].inputs['Base Color']); nt.nodes['Principled BSDF'].inputs['Coat Weight'].default_value=.5
nt.links.new(t.outputs[0],nt.nodes['Principled BSDF'].inputs['Emission Color']); nt.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.04
Mvo=mat('vo','#5E9E1E',.35,sss=.2); R=.63; n=120; W3=Matrix.Translation((C-1.20,-.12,3.02))@Matrix.Rotation(math.radians(14),4,'Z')
for y,fl in((-.05,0),(.05,1)):
    P=[W3@Vector((R*math.cos(2*math.pi*i/n),y,R*math.sin(2*math.pi*i/n))) for i in range(n)]; o=ob('c',P,[tuple(range(n))[::-1] if fl else tuple(range(n))],Mc); u=o.data.uv_layers.new()
    for l in o.data.loops: g=2*math.pi*l.vertex_index/n; u.data[l.index].uv=(.5+.5*math.cos(g),.5+.5*math.sin(g))
P=[W3@Vector((R*math.cos(2*math.pi*i/n),y,R*math.sin(2*math.pi*i/n))) for i in range(n) for y in(-.05,.05)]; ob('v',P,[(2*i,2*((i+1)%n),2*((i+1)%n)+1,2*i+1) for i in range(n)],Mvo,True)
# tuong, ban
Mt=mat('tuong','#FBF7F2',.9); nt=Mt.node_tree; z=nt.nodes.new('ShaderNodeTexNoise'); z.inputs['Scale'].default_value=18; z.inputs['Detail'].default_value=8; bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.06; bp.inputs['Distance'].default_value=.05; tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'],z.inputs['Vector']); nt.links.new(z.outputs['Fac'],bp.inputs['Height']); nt.links.new(bp.outputs['Normal'],nt.nodes['Principled BSDF'].inputs['Normal'])
Y=3.2; ob('t',[(-40,Y,-1),(40,Y,-1),(40,Y,40),(-40,Y,40)],[(0,1,2,3)],Mt)
Mb=mat('ban','#F1EAE2',.22); nt=Mb.node_tree; tc=nt.nodes.new('ShaderNodeTexCoord'); w=nt.nodes.new('ShaderNodeTexNoise'); w.inputs['Scale'].default_value=.55; w.inputs['Detail'].default_value=12; w.inputs['Roughness'].default_value=.62; w.inputs['Distortion'].default_value=1.6; nt.links.new(tc.outputs['Object'],w.inputs['Vector']); cr=nt.nodes.new('ShaderNodeValToRGB'); e=cr.color_ramp.elements; e[0].position=.40; e[0].color=lin('#F3ECE4'); e[1].position=.60; e[1].color=lin('#F1EAE2'); q=e.new(.50); q.color=lin('#D9CEC3'); q=e.new(.47); q.color=lin('#EFE7DE'); nt.links.new(w.outputs['Fac'],cr.inputs[0]); nt.links.new(cr.outputs[0],nt.nodes['Principled BSDF'].inputs['Base Color']); ob('b',[(-40,-20,0),(40,-20,0),(40,Y,0),(-40,Y,0)],[(0,1,2,3)],Mb)
# la dua
ML=[mat('l%d'%i,c,.42) for i,c in enumerate(('#3C6E22','#2B5A1B','#557F2C','#234D17'))]; Ms=mat('song','#8DB83E',.45)
def ladua(g,dir,dai,cong,n=30,L=2.6,rong=.10,bong=False,up=(0,-1,0)):
    """g: goc, dir: huong song la, cong: do ru xuong"""
    p=Vector(g); d=Vector(dir).normalized(); u=Vector(up); pts=[]
    for i in range(n+1): pts.append((p.copy(),d.copy())); p=p+d*(dai/n); d=(d+Vector((0,0,-cong/n))).normalized()
    for i in range(len(pts)-1):
        a_,b_=pts[i][0],pts[i+1][0]; s=(b_-a_).cross(u).normalized()*.03*(1-.7*i/n); ob('s',[a_-s,b_-s,b_+s,a_+s],[(0,1,2,3)],Ms)
    for i,(q,d) in enumerate(pts[2:],2):
        f=i/n; l=L*(math.sin(math.pi*(.18+.78*f))**.7)*random.uniform(.9,1.08)
        for sd in(-1,1):
            s=d.cross(u).normalized()*sd; h=(s*(.95-.45*f)+d*(.45+.75*f)+u*random.uniform(-.05,.22)).normalized(); vs=[];m=9; c=q.copy(); w_=h.cross(u).normalized(); ru=random.uniform(.25,.55)
            for k in range(m+1):
                t=k/m; r=rong*(math.sin(math.pi*min(1,t*.86+.10))**.8)*(1 if k<m else 0); vs+=[c-w_*r+u*-.03*0,c+u*r*.35,c+w_*r]; c=c+h*(l/m); h=(h+Vector((0,0,-ru/m))).normalized(); w_=h.cross(u).normalized()
            fs=[(3*k+j,3*k+j+1,3*k+j+4,3*k+j+3) for k in range(m) for j in(0,1)]; o=ob('la',vs,fs,random.choice(ML),True)
            if bong: o.visible_camera=False
ladua((-7.0,2.0,9.75),(1,.02,.10),4.2,1.5,34,2.7,.050); ladua((-7.4,1.6,9.0),(.80,-.03,.05),3.3,1.3,30,2.5,.050)
ladua((-12.0,-2.0,8.3),(1,0,.30),4.6,1.5,22,2.7,.075,True); ladua((-11.3,-2.4,11.6),(1,0,.10),3.6,1.4,20,2.5,.075,True)
# anh sang
l=bpy.data.lights.new('s','SUN'); l.energy=1.75; l.angle=math.radians(2.2); l.color=(1,.975,.94); o=bpy.data.objects.new('s',l); sc.collection.objects.link(o); o.rotation_euler=Vector((.62,.70,-.55)).to_track_quat('-Z','Y').to_euler()
def soft(x,y,z,w,h,p,to,c=(1,1,1)):
    l=bpy.data.lights.new('a','AREA'); l.shape='RECTANGLE'; l.size=w; l.size_y=h; l.energy=p; l.color=c; o=bpy.data.objects.new('a',l); sc.collection.objects.link(o); o.location=(x,y,z); o.rotation_euler=(Vector(to)-o.location).to_track_quat('-Z','Y').to_euler()
soft(6,-7,6,2.2,7,250,(0,0,2)); soft(-6,-6,4,1.2,6,110,(0,0,2))
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; bg=w.node_tree.nodes['Background']; bg.inputs[0].default_value=(1,.98,.955,1); bg.inputs[1].default_value=.50
Mtoi=mat('toi','#1B2A33',.9)
for X in(-5.2,5.2):
    o=ob('tam',[(X,-3.5,-.0),(X,1.5,0),(X,1.5,6),(X,-3.5,6)],[(0,1,2,3)],Mtoi); o.visible_camera=False; o.visible_shadow=False; o.visible_diffuse=False
# may anh thang goc: diem goc (0,0,0) nam o (500,929) ban ve
x0,y0,x1,y1=VUNG or(0,0,1000,1100); cd=bpy.data.cameras.new('c'); cam=bpy.data.objects.new('c',cd); sc.collection.objects.link(cam); sc.camera=cam; cd.type='ORTHO'; cd.sensor_fit='HORIZONTAL'; cd.ortho_scale=(x1-x0)/100; cd.clip_end=200
up=Vector((0,math.sin(TH),math.cos(TH))); fw=Vector((0,math.cos(TH),-math.sin(TH))); cam.location=Vector((((x0+x1)/2-500)/100,0,0))+up*((929-(y0+y1)/2)/100)-fw*30; cam.rotation_euler=(math.pi/2-TH,0,0)
r=sc.render; r.resolution_x=RW; r.resolution_y=round(RW*(y1-y0)/(x1-x0)); r.engine='CYCLES'; c=sc.cycles; c.device='CPU'; c.samples=SPP; c.use_adaptive_sampling=True; c.adaptive_threshold=.02; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=16; c.transmission_bounces=14; c.sample_clamp_indirect=4; c.caustics_reflective=False; c.caustics_refractive=True; c.blur_glossy=1
sc.view_settings.view_transform='Standard'; r.image_settings.file_format='PNG'; r.image_settings.color_depth='16'; r.filepath=OUT
t=time.time(); bpy.ops.render.render(write_still=True); print('RENDER',round(time.time()-t),'s')

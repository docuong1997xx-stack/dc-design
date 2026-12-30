import bpy,math,sys,random,time,os
from mathutils import Vector
a=sys.argv[sys.argv.index('--')+1:]; VIEW,MODE,OUT,RW,RH,SPP=a[0],a[1],a[2],int(a[3]),int(a[4]),int(a[5])
NIGHT=MODE!='ngay'; OFF=MODE=='tat'; HERE=os.path.dirname(os.path.abspath(__file__)); rad=math.radians; random.seed(7)
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
def lin(h): return tuple((c/12.92 if c<=.04045 else((c+.055)/1.055)**2.4) for c in(int(h[i:i+2],16)/255 for i in(1,3,5)))+(1,)
def lp(nt,sock,cam,light):
    l=nt.nodes.new('ShaderNodeLightPath'); m=nt.nodes.new('ShaderNodeMix'); m.inputs[2].default_value=light; m.inputs[3].default_value=cam; nt.links.new(l.outputs['Is Camera Ray'],m.inputs[0]); nt.links.new(m.outputs[0],sock)
def mat(n,c,rough=.5,metal=0,emit=0,light=None,coat=0,tex=None):
    m=bpy.data.materials.new(n); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=lin(c); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal; b.inputs['Coat Weight'].default_value=coat
    if tex:
        t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(tex,check_existing=True); t.interpolation='Cubic'
        if emit: nt.links.new(t.outputs[0],b.inputs['Emission Color']); b.inputs['Base Color'].default_value=(.02,.02,.02,1); b.inputs['Specular IOR Level'].default_value=.25
        else: nt.links.new(t.outputs[0],b.inputs['Base Color'])
    elif emit: b.inputs['Emission Color'].default_value=lin(c)
    if emit: lp(nt,b.inputs['Emission Strength'],emit,light if light is not None else emit)
    return m
def add(o,m): sc.collection.objects.link(o); o.data.materials.append(m); return o
class G:  # nhom co goc xoay
    def __init__(s,x=0,y=0,r=0,z=0): s.e=bpy.data.objects.new('g',None); sc.collection.objects.link(s.e); s.e.location=(x,y,z); s.e.rotation_euler=(0,0,rad(r))
    def box(s,x0,x1,y0,y1,z0,z1,m,bev=0):
        me=bpy.data.meshes.new('b'); v=[(x,y,z) for x in(x0,x1) for y in(y0,y1) for z in(z0,z1)]; me.from_pydata(v,[],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]); o=add(bpy.data.objects.new('b',me),m); o.parent=s.e
        if bev: q=o.modifiers.new('b','BEVEL'); q.width=bev; q.segments=3
        return o
    def quad(s,P,m):
        me=bpy.data.meshes.new('q'); me.from_pydata(P,[],[(0,1,2,3)]); u=me.uv_layers.new(); 
        for i,c in enumerate(((0,0),(1,0),(1,1),(0,1))): u.data[i].uv=c
        o=add(bpy.data.objects.new('q',me),m); o.parent=s.e; return o
    def cyl(s,x,y,z,r,h,m,r2=None,rot=(0,0,0),n=40):
        bpy.ops.mesh.primitive_cone_add(vertices=n,radius1=r,radius2=r if r2 is None else r2,depth=h,location=(x,y,z),rotation=rot); o=bpy.context.object; o.data.materials.append(m); bpy.ops.object.shade_smooth_by_angle(); o.parent=s.e; return o
    def ball(s,x,y,z,r,m,sz=1):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=(x,y,z),segments=32,ring_count=16); o=bpy.context.object; o.scale=(1,1,sz); o.data.materials.append(m); bpy.ops.object.shade_smooth(); o.parent=s.e; return o
def light(kind,loc,e,col,size=1,rot=None,to=None,sy=None):
    l=bpy.data.lights.new('l',kind); l.energy=e; l.color=col
    if kind=='AREA':
        l.size=size
        if sy: l.shape='RECTANGLE'; l.size_y=sy
    elif kind=='SUN': l.angle=rad(size)
    else: l.shadow_soft_size=size
    o=bpy.data.objects.new('l',l); o.location=loc; sc.collection.objects.link(o)
    if to: o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    elif rot: o.rotation_euler=rot
    o.visible_camera=False; return o
import json
Msat=mat('sat','#141518',.42,.35); Mgo=mat('go','#7A4B28',.55); Mvien=mat('vien','#1A1B1E',.4,.2); Mgach=None
EM=.10 if OFF else 1.0 if NIGHT else .62; EL=.01 if OFF else 5.5 if NIGHT else .5
MT={}
def mt(k):
    if k not in MT:
        MT[k]=mat('m'+k,'#FFFFFF',.25,emit=EM,light=EL,tex=f'{HERE}/tx/{k}.png')
        if OFF or not NIGHT:
            nt=MT[k].node_tree; nt.links.new([n for n in nt.nodes if n.type=='TEX_IMAGE'][0].outputs[0],nt.nodes['Principled BSDF'].inputs['Base Color'])
    return MT[k]
def tuong(c1,c2,gach=False,x0=-9,x1=9,y=0,z1=5):
    m=bpy.data.materials.new('tuong'); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=.82
    tc=nt.nodes.new('ShaderNodeTexCoord'); sx=nt.nodes.new('ShaderNodeSeparateXYZ'); cx=nt.nodes.new('ShaderNodeCombineXYZ'); nt.links.new(tc.outputs['Object'],sx.inputs[0]); nt.links.new(sx.outputs[0],cx.inputs[0]); nt.links.new(sx.outputs[2],cx.inputs[1])
    nz=nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=60 if not gach else 30; nz.inputs['Detail'].default_value=9; nt.links.new(cx.outputs[0],nz.inputs['Vector']); bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.45; bp.inputs['Distance'].default_value=.006; nt.links.new(nz.outputs['Fac'],bp.inputs['Height'])
    if gach:
        br=nt.nodes.new('ShaderNodeTexBrick'); nt.links.new(cx.outputs[0],br.inputs['Vector']); br.offset=.5
        for k,v in(('Scale',1),('Brick Width',.23),('Row Height',.075),('Mortar Size',.006),('Mortar Smooth',.3),('Bias',-.1)): br.inputs[k].default_value=v
        br.inputs['Color1'].default_value=lin(c1); br.inputs['Color2'].default_value=lin(c2); br.inputs['Mortar'].default_value=lin('#1B1A1C'); nt.links.new(br.outputs['Color'],b.inputs['Base Color'])
        b2=nt.nodes.new('ShaderNodeBump'); b2.invert=True; b2.inputs['Strength'].default_value=.8; b2.inputs['Distance'].default_value=.012; nt.links.new(br.outputs['Fac'],b2.inputs['Height']); nt.links.new(bp.outputs['Normal'],b2.inputs['Normal']); nt.links.new(b2.outputs['Normal'],b.inputs['Normal'])
    else:
        rp=nt.nodes.new('ShaderNodeMix'); rp.data_type='RGBA'; n2=nt.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=2.2; n2.inputs['Detail'].default_value=6; nt.links.new(cx.outputs[0],n2.inputs['Vector']); nt.links.new(n2.outputs['Fac'],rp.inputs[0]); rp.inputs[6].default_value=lin(c1); rp.inputs[7].default_value=lin(c2); nt.links.new(rp.outputs[2],b.inputs['Base Color']); nt.links.new(bp.outputs['Normal'],b.inputs['Normal'])
    O.box(x0,x1,y,y+.2,0,z1,m)
def san():
    m=mat('via','#4A4B4F',.42); nt=m.node_tree; b=nt.nodes['Principled BSDF']; tc=nt.nodes.new('ShaderNodeTexCoord'); br=nt.nodes.new('ShaderNodeTexBrick'); nt.links.new(tc.outputs['Object'],br.inputs['Vector'])
    for k,v in(('Scale',1),('Brick Width',.6),('Row Height',.6),('Mortar Size',.005)): br.inputs[k].default_value=v
    br.inputs['Color1'].default_value=lin('#5B5A5C'); br.inputs['Color2'].default_value=lin('#4D4C50'); br.inputs['Mortar'].default_value=lin('#26262A'); nt.links.new(br.outputs['Color'],b.inputs['Base Color']); O.box(-30,30,-30,3,-.05,0,m)
def dia(g,r,y,m,sau=False,n=96):
    me=bpy.data.meshes.new('d'); P=[(r*math.cos(2*math.pi*i/n),y,r*math.sin(2*math.pi*i/n)) for i in range(n)]; me.from_pydata(P,[],[tuple(range(n)) if not sau else tuple(range(n))[::-1]]); u=me.uv_layers.new()
    for l in me.loops: p=P[l.vertex_index]; u.data[l.index].uv=(.5+(-1 if sau else 1)*p[0]/(2*r),.5+p[2]/(2*r))
    o=add(bpy.data.objects.new('d',me),m); o.parent=g.e; return o
def hop(k,x,y,z,w,h,r=0,d=.14,tron=False,mau=(1,.95,.85),hai=False):
    """hop den: k = mat in, w x h (m); hai = 2 mat"""
    g=G(x,y,r,z); M=mt(k); a,b=w/2,h/2; e=.012
    if tron:
        g.cyl(0,0,0,a,d,Mvien,rot=(rad(90),0,0),n=128); dia(g,a-.012,-d/2-.002,M); hai and dia(g,a-.012,d/2+.002,M,True)
    else:
        g.box(-a,a,-d/2,d/2,-b,b,Mvien,.006); g.quad([(-a+e,-d/2-.002,-b+e),(a-e,-d/2-.002,-b+e),(a-e,-d/2-.002,b-e),(-a+e,-d/2-.002,b-e)],M)
        if hai: g.quad([(a-e,d/2+.002,-b+e),(-a+e,d/2+.002,-b+e),(-a+e,d/2+.002,b-e),(a-e,d/2+.002,b-e)],M)
    if NIGHT and not OFF and not hai: l=light('AREA',(0,d/2+.01,0),11,mau,w*.92,sy=h*.92); l.data.shape='DISK' if tron else 'RECTANGLE'; l.parent=g.e; l.rotation_euler=(rad(90),0,0)   # hat sang vien
    return g
def treo(k,x,z,w,h,tron=False):   # hop 2 mat treo tay do vuong goc tuong
    y=-.24-w/2; g=hop(k,x,y,z,w,h,-90,.15,tron,hai=True); T=z+h/2+.16
    O.box(x-.022,x+.022,-.24-w-.02,-.0,T,T+.05,Msat,.004); O.box(x-.06,x+.06,-.03,0,T-.20,T+.17,Msat,.006)
    for yy in(y-w*.3,y+w*.3): O.cyl(x,yy,(T+z+h/2)/2 if not tron else (T+z+math.sqrt((w/2)**2-(w*.3)**2))/2,.009,(T-z-h/2)+.02 if not tron else T-z-math.sqrt((w/2)**2-(w*.3)**2)+.02,Msat,n=16)
    return g
def cay(x,y,s=1,n=260):
    random.seed(int(x*100)); O.cyl(x,y,.22*s,.17*s,.44*s,mat('chau%.2f'%x,'#D8D2C6',.7),.22*s); M=[mat('la%d%.2f'%(i,x),c,.45) for i,c in enumerate(('#2F6B33','#3F8440','#265A2C'))]
    for _ in range(n):
        t=random.random()*2*math.pi; q=random.random()**.6*.36*s; z=(.5+random.random()*.85)*s; X,Y=x+q*math.cos(t),y+q*math.sin(t); u=Vector((math.cos(t)*.9,math.sin(t)*.9,random.uniform(-.2,.9))).normalized()*.15*s; v=u.cross(Vector((0,0,1))).normalized()*.038*s; p=Vector((X,Y,z))
        me=bpy.data.meshes.new('l'); me.from_pydata([p,p+u*.5+v,p+u,p+u*.5-v],[],[(0,1,2,3)]); add(bpy.data.objects.new('l',me),random.choice(M))
def cua(x0,x1,z0=.0,z1=2.25):   # cua kinh sang am
    Mk=mat('kinh%.1f'%x0,'#FFC277',.3,emit=(.42 if NIGHT else .30),light=(1.3 if NIGHT else .3)); O.box(x0,x1,-.02,.02,z0,z1,Mk); n=max(2,round((x1-x0)/.75))
    for i in range(n+1): X=x0+(x1-x0)*i/n; O.box(X-.03,X+.03,-.06,0,z0,z1,Msat,.004)
    for z in(z0+.03,z1*.72,z1): O.box(x0-.03,x1+.03,-.06,0,z-.03,z+.03,Msat,.004)
    Mb=mat('sang%.1f'%x0,'#FFE7BD',.4,emit=1.6 if NIGHT else .9,light=2)
    for i in range(n): X=x0+(x1-x0)*(i+.5)/n; O.ball(X,-.035,z1*.60+.08*(i%2),.05,Mb); O.box(X-.004,X+.004,-.03,-.024,z1*.62,z1*.72,Msat)
    Mv=mat('vat%.1f'%x0,'#6B3E1E',.6); O.box(x0,x1,-.035,-.021,z0+.0,z0+.78,Mv)
W=sc.world=bpy.data.worlds.new('w'); W.use_nodes=True; bg=W.node_tree.nodes['Background']; O=G()
def troi():
    if NIGHT: bg.inputs[0].default_value=(.10,.14,.30,1); bg.inputs[1].default_value=.16 if not OFF else .15; light('AREA',(-2.5,-4.5,4.6),70 if not OFF else 38,(.70,.80,1),3.2,to=(0,0,1.8))
    else: bg.inputs[0].default_value=(.72,.85,1,1); bg.inputs[1].default_value=.9; light('SUN',(0,0,9),3.1,(1,.95,.86),1.2,rot=(rad(48),0,rad(-40)))
def neon(x,z,s=.9,y=0):
    b=O.box(x-s/2,x+s/2,y-.045,y-.02,z-s*.78125,z+s*.78125,mat('bang','#0B0A0D',.62),.006)
    for X in(-1,1):
        for Z in(-1,1): O.cyl(x+X*s*.47,y-.047,z+Z*s*.755,.008,.012,mat('oc','#C9CCD0',.3,.8),rot=(rad(90),0,0),n=20)
    for i,(c,L) in enumerate(json.load(open(f'{HERE}/net.json'))):
        cu=bpy.data.curves.new('n','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.0042*s/.9; cu.bevel_resolution=3; cu.use_fill_caps=True
        for t in L:
            sp=cu.splines.new('POLY'); sp.points.add(len(t)-1)
            for q,(u,v) in zip(sp.points,t): q.co=(x+(u/1000-.5)*s,y-.056,z-(v/1000-.78125)*s,1)
        m=mat('ne%d'%i,c if not OFF else '#CFCFD2',.35,emit=0 if OFF else 1.05,light=0 if OFF else 34); add(bpy.data.objects.new('n',cu),m)
VC={'E':(1,.9,.7),'F':(.6,1,.94),'G':(1,.75,.85),'H':(1,.86,.45)}
def day(K):   # mot day tiem: 4 hop den tren tuong
    troi(); san(); tuong('#8A8F97','#A0A5AC'); O.box(-9,9,-.05,0,3.12,3.2,Msat); [cua(-1.62+1.08*i-.46,-1.62+1.08*i+.46,0,1.28) for i in range(-1,5)]; light('AREA',(0,-2.2,4.2),42,(.80,.86,1),4,to=(0,0,2.2))
    for i,k in enumerate(K): X=-1.62+1.08*i; w,h,t={'E':(.96,.66,0),'F':(.84,.84,1),'G':(.80,.80,0),'H':(.66,.98,0)}[k]; hop(k,X,-.11,1.98,w,h,0,.14,t,VC[k])
    for X in(-2.16,-1.08,0,1.08,2.16): O.box(X-.02,X+.02,-.04,0,0,3.12,Msat)
def pho(x=.75):   # goc nhin doc via he
    troi(); san(); tuong('#8C8F94','#9BA0A6',x1=x); tuong('#6E5240','#7C5D49',True,x0=x+3.2,x1=16); tuong('#8C8F94','#9BA0A6',x0=x,x1=x+3.2,y=.0,z1=5) if 0 else O.box(x,x+3.2,0,.2,2.25,5,mat('lam','#5B3A22',.6)); cua(x,x+3.2)
    for i in range(16): O.box(x+.1+i*.2,x+.14+i*.2,-.05,0,2.4,3.6,Mgo,.004)
    O.box(x-.1,x+3.3,-.75,0,2.30,2.36,Msat,.01); cua(x+4,x+7); cay(x+.35,-.42,.8) ; cay(x+3.5,-.42,.9)
    if NIGHT: light('AREA',(x+1.6,-.6,2.2),26,(1,.78,.5),2.4,sy=.5,to=(x+1.6,-.8,0))
def studio(c1,c2):
    bg.inputs[0].default_value=lin(c1); bg.inputs[1].default_value=.55; O.box(-30,30,0,.1,-5,30,mat('st',c2,.6)); light('AREA',(-2.5,-3.4,4.4),170,(1,.97,.92),2.4,to=(0,0,2)); light('AREA',(3.0,-2.2,2.0),45,(.86,.92,1),2,to=(0,0,2))
cams={'N1':((-.75,-3.35,1.55),(0,0,1.80),43,4),'N2':((1.15,-3.0,1.30),(0,0,1.79),41,4),'N3':((-.62,-1.62,1.86),(.0,0,2.12),33,4),'N4':((.55,-1.55,1.42),(.0,0,1.40),33,4),
'E1':((-2.35,-2.55,1.62),(.10,-.72,2.28),41,3.2),'F1':((-2.10,-2.35,1.50),(.05,-.66,2.25),41,3.2),'P1':((-.0,-5.0,1.62),(0,0,1.98),58,5.6),'P2':((0,-4.6,2.35),(0,0,1.96),53,5.6),'S1':((-1.45,-2.9,2.45),(0,-.05,2.0),46,8)}
if VIEW[0]=='N':
    troi(); san(); tuong('#5A3A34','#472E2B',True); neon(0,1.80,.93 if VIEW in('N1','N2') else 1.12)
    if NIGHT: light('AREA',(1.8,-2.6,3.6),14 if not OFF else 34,(1,.78,.55),1.4,to=(0,0,1.7))
elif VIEW=='E1': pho(); treo('E',0,2.28,.98,.68)
elif VIEW=='F1': pho(.8); treo('F',0,2.25,.84,.84,True)
elif VIEW=='P1': day('EFGH')
elif VIEW=='P2': day('HGEF')
elif VIEW=='S1': studio('#F4D9A8','#E9C98E'); hop('G',0,-.12,2.0,.86,.86,0,.16)
l_,t_,f_,ap=cams[VIEW]; cd=bpy.data.cameras.new('c'); cam=bpy.data.objects.new('c',cd); sc.collection.objects.link(cam); sc.camera=cam; cam.location=l_; cam.rotation_euler=(Vector(t_)-Vector(l_)).to_track_quat('-Z','Y').to_euler(); cd.lens=f_; cd.sensor_fit='VERTICAL' if RW>RH else 'AUTO'; cd.sensor_height=36
cd.dof.use_dof=True; cd.dof.aperture_fstop=ap; cd.dof.focus_distance=(Vector(t_)-Vector(l_)).length
r=sc.render; r.resolution_x=RW; r.resolution_y=RH; r.engine='CYCLES'; c=sc.cycles; c.device='CPU'; c.samples=SPP; c.use_adaptive_sampling=True; c.adaptive_threshold=.03; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=4; c.sample_clamp_indirect=3; c.caustics_reflective=False; c.caustics_refractive=False
sc.view_settings.view_transform='Standard'; r.image_settings.file_format='OPEN_EXR'; r.image_settings.color_depth='16'; r.filepath=OUT
t=time.time(); bpy.ops.render.render(write_still=True); print('RENDER',VIEW,MODE,round(time.time()-t,1),'s')

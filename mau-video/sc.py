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
# ---------- vat lieu
WARM=(1,.70,.38,1)
dark=K!='1'
Mnen=mat('nen','#141517' if DC else '#0F2F57',.42,0,.2)
Mvien=mat('vien',gr['vien']['color'],.34,.35 if K in'1234' else 0,.5)
Mmica=mat('mica','#FFFAEE',.3,emit=(1,.80,.52,1),cam=1.2,light=6) if NIGHT else mat('mica','#FBF4E4',.3)
Mhong=mat('hong','#EFEDE7',.5); Mde=mat('de',next((gr[g]['color'] for g in gr if g.startswith('de-vien')),'#4A2917'),.45)
Mvang=mat('vang','#F6F5F0',.035,0,.5,emit=((1,.80,.40,1) if DC else (1,.95,.86,1)),cam=1.0,light=3.2) if NIGHT and not OFF else mat('vang','#E9E7E1',.035,0,.5)
Mnho=mat('nho',gr['chu-dich-vu']['color'] if K=='1' or NIGHT else '#DBDAD4',.035,0,.26 if K=='1' else .6)
Mdo=mat('mdo','#0F2F57',.42,0,.2)
def items(g): return [p for n,p in gr[g]['items']] if g in gr else []
R=meta['R']
o=shape('than-bien',items('nen-alu')[0],-60,0,Mnen)
shape('vien',items('vien')[0],0,40,Mvien,1.2)
for p in items('de-vien-nau')+items('de-vien-kem'): shape('de',p,0,8,Mde,.5)
for p in items('mat-mica-vang'): shape('hong',p,0,47,Mhong); shape('mat',p,47,50,Mvang,.7)
for g in('dai-lien-he','bieu-tuong','vach-trang-tri'):
    for p in items(g): shape(g,p,0,8,Mnho,.5)
for p in items('hd-vien'): shape('hdv',p,0,80,Mvien,1.5)
for p in items('hd-mica'): shape('hdi',p,60,72,Mvang)
for p in items('hd-mat'): shape('hdm',p,72,76,Mdo)
W=sc.world=bpy.data.worlds.new('w'); W.use_nodes=True; bg=W.node_tree.nodes['Background']
def sun(e,rot,ang,col):
    l=bpy.data.lights.new('s','SUN'); l.energy=e; l.angle=ang; l.color=col; o=bpy.data.objects.new('s',l); o.rotation_euler=rot; sc.collection.objects.link(o)
def area(loc,size,e,col,rot=(0,0,0),sy=None):
    l=bpy.data.lights.new('a','AREA'); l.energy=e; l.color=col; l.size=size
    if sy: l.shape='RECTANGLE'; l.size_y=sy
    o=bpy.data.objects.new('a',l); o.location=loc; o.rotation_euler=rot; sc.collection.objects.link(o); return o
rad=math.radians
if NIGHT: bg.inputs[0].default_value=(.25,.25,.30,1); bg.inputs[1].default_value=.22 if VIEW!='thang' else .24
else:
    bg.inputs[0].default_value=(.92,.95,1,1); bg.inputs[1].default_value=.60
    sun(2.95,(rad(48),0,rad(-38)),rad(1.2),(1,.95,.86))
if 1:
    Mw=mat('tuong','#B9A68F' if DC else '#A8B4BA',.85,bump=.5,bscale=60); Mt=mat('khung','#2B2724' if DC else '#6B4427',.4,.1); Mst=mat('da','#8E8880',.7,bump=.25,bscale=30)
    box(-6,6,0,.25,ZB-.10,6,Mw); box(-6,-2.5,0,.25,0,ZB-.10,Mw); box(2.5,6,0,.25,0,ZB-.10,Mw)
    box(-6,-2.5,-.02,.0,0,.35,Mst); box(2.5,6,-.02,.0,0,.35,Mst)
    # phao chi tren bien
    box(-6,6,-.07,0,ZB+.98,ZB+1.06,Mw,.01)
    # khung cua kinh
    T=.06; ZT=ZB-.10
    for x in(-2.5,-1.25,-.55,.55,1.25,2.5-T): box(x if x in(-2.5,2.5-T) else x-T/2,x+T if x in(-2.5,2.5-T) else x+T/2,.05,.13,.12,ZT,Mt,.004)
    box(-2.495,2.495,.053,.127,ZT-T,ZT-.001,Mt,.003); box(-2.495,2.495,.053,.127,2.16,2.22,Mt,.003)
    box(-2.495,-.581,.054,.126,.121,.30,Mt,.003); box(.581,2.495,.054,.126,.121,.30,Mt,.003); box(-.52,.52,.06,.12,.13,.21,Mt,.004)
    Mg=mat('tay','#C9A26A',.25,.9)
    for x in(-.10,.10): box(x-.012,x+.012,-.01,.012,.85,1.55,Mg,.005)
    box(-.012,.012,.05,.12,.12,2.16,Mt)
    gl=bpy.data.materials.new('kinh'); gl.use_nodes=True; nt=gl.node_tree; nt.nodes.clear(); ou=nt.nodes.new('ShaderNodeOutputMaterial'); mx=nt.nodes.new('ShaderNodeMixShader'); tr=nt.nodes.new('ShaderNodeBsdfTransparent'); gs=nt.nodes.new('ShaderNodeBsdfGlossy'); fr=nt.nodes.new('ShaderNodeFresnel'); fr.inputs[0].default_value=1.5
    tr.inputs[0].default_value=(.86,.90,.88,1); gs.inputs['Roughness'].default_value=.02; nt.links.new(fr.outputs[0],mx.inputs[0]); nt.links.new(tr.outputs[0],mx.inputs[1]); nt.links.new(gs.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],ou.inputs[0])
    me=bpy.data.meshes.new('g'); me.from_pydata([(-2.5,.09,.12),(2.5,.09,.12),(2.5,.09,ZT),(-2.5,.09,ZT)],[],[(0,1,2,3)]); add(bpy.data.objects.new('g',me),gl)
    # noi that don gian
    Mi=mat('trong','#E4D6C2',.9); Mf=mat('san','#8A6A4C',.4); Mq=mat('quay','#C7A77F',.5); Mm=mat('guong','#CFCBC4',.35,.55); Mv=mat('rem','#F3EBDD',.9)
    box(-2.5,2.5,3.4,3.5,0,ZT,Mi); box(-2.6,-2.5,.25,3.5,0,ZT,Mi); box(2.5,2.6,.25,3.5,0,ZT,Mi); box(-2.5,2.5,.13,3.5,ZT,ZT+.1,Mi); box(-2.5,2.5,.13,3.5,.02,.12,Mf)
    box(-2.0,-.75,2.0,2.5,.12,1.15,Mq,.02); box(-2.06,-.69,1.95,2.55,1.15,1.20,Mi,.01)
    for x in(.75,1.75):
        me=bpy.data.meshes.new('m'); n=48; me.from_pydata([(x+.36*math.cos(i*2*math.pi/n),3.38,1.62+.5*math.sin(i*2*math.pi/n)) for i in range(n)],[],[tuple(range(n))]); add(bpy.data.objects.new('m',me),Mm)
        box(x-.40,x+.40,3.0,3.4,.92,.98,Mq,.01); box(x-.25,x+.25,2.35,2.8,.55,.65,Mv,.04); box(x-.25,x+.25,2.30,2.38,.62,1.12,Mv,.04); box(x-.03,x+.03,2.55,2.61,.12,.55,Mt)
    Ml=mat('den','#FFFFFF',.5,emit=WARM,cam=1.3 if NIGHT else 1.0,light=3)
    for x in(-1.7,-1.05,.75,1.75):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.09,location=(x,2.1,2.0),segments=32,ring_count=16); o=bpy.context.object; o.data.materials.append(Ml); bpy.ops.object.shade_smooth(); box(x-.004,x+.004,2.096,2.104,2.08,ZT,Mt)
    area((0,1.8,ZT-.03),4.2,34 if NIGHT else 58,(1,.80,.58) if NIGHT else (1,.93,.84),sy=2.2)
    # via he
    mg=bpy.data.materials.new('he'); mg.use_nodes=True; nt=mg.node_tree; b=nt.nodes['Principled BSDF']; br=nt.nodes.new('ShaderNodeTexBrick'); tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'],br.inputs['Vector'])
    br.offset=0; br.inputs['Scale'].default_value=1; br.inputs['Brick Width'].default_value=.6; br.inputs['Row Height'].default_value=.6; br.inputs['Mortar Size'].default_value=.006; br.inputs['Color1'].default_value=lin('#99948C'); br.inputs['Color2'].default_value=lin('#8F8A83'); br.inputs['Mortar'].default_value=lin('#5D5A55'); nt.links.new(br.outputs['Color'],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.6
    me=bpy.data.meshes.new('he'); me.from_pydata([(-14,-14,0),(14,-14,0),(14,.3,0),(-14,.3,0)],[],[(0,1,2,3)]); add(bpy.data.objects.new('he',me),mg)
    box(-2.56,2.56,-.33,.13,0,.12,Mst,.01)
    # hai chau cay tron
    random.seed(4); Mc=mat('chau','#3A3532',.6); Mla=[mat('la%d'%i,c,.55) for i,c in enumerate(('#3E5B2E','#4C6E38','#334E28'))]
    for cx in(-2.92,2.92):
        cy=-.36; bpy.ops.mesh.primitive_cone_add(vertices=48,radius1=.17,radius2=.23,depth=.46,location=(cx,cy,.23)); o=bpy.context.object; o.data.materials.append(Mc); bpy.ops.object.shade_smooth_by_angle()
        V=[];F=[];mi=[]
        for i in range(5200):
            u=random.uniform(-1,1);t=random.uniform(0,2*math.pi);r=.33*random.uniform(.80,1.03);s=math.sqrt(1-u*u);n=(s*math.cos(t),s*math.sin(t),u);c=(cx+r*n[0],cy+r*n[1],.76+r*n[2])
            q=[random.gauss(0,1) for _ in range(3)];d=sum(x*y for x,y in zip(q,n)); q=[x-.6*d*y for x,y in zip(q,n)];l=math.sqrt(sum(x*x for x in q));q=[x/l for x in q]
            w=[n[1]*q[2]-n[2]*q[1],n[2]*q[0]-n[0]*q[2],n[0]*q[1]-n[1]*q[0]];k=len(V);L=.030;Wd=.011
            V+=[tuple(c[j]-L*q[j] for j in range(3)),tuple(c[j]+Wd*w[j] for j in range(3)),tuple(c[j]+L*q[j] for j in range(3)),tuple(c[j]-Wd*w[j] for j in range(3))];F.append((k,k+1,k+2,k+3))
        me=bpy.data.meshes.new('la');me.from_pydata(V,[],F);o=bpy.data.objects.new('la',me);sc.collection.objects.link(o)
        for m_ in Mla: me.materials.append(m_)
        for p in me.polygons: p.material_index=random.randrange(3)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.27,location=(cx,cy,.76)); bpy.context.object.data.materials.append(Mla[2])
    if NIGHT: area((-4,-6,5),1.2,(130 if K=='1' else 185),(1,.80,.58),(rad(52),0,rad(-32)))
# tam phan chieu (chi thay trong phan xa): tao vet bong tren mica; alu nham nen chi anh mo
def card(xc,w,e,ztop=9,zbot=-3,sl=.42,y=-9.2):
    m=bpy.data.materials.new('card'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); o_=nt.nodes.new('ShaderNodeOutputMaterial'); em=nt.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value=(1,.98,.95,1); em.inputs[1].default_value=e; nt.links.new(em.outputs[0],o_.inputs[0])
    f=lambda z:xc+sl*(z-3.1); me=bpy.data.meshes.new('card'); me.from_pydata([(f(zbot)-w/2,y,zbot),(f(zbot)+w/2,y,zbot),(f(ztop)+w/2,y,ztop),(f(ztop)-w/2,y,ztop)],[],[(0,1,2,3)])
    o=bpy.data.objects.new('card',me); sc.collection.objects.link(o); me.materials.append(m)
    o.visible_camera=False; o.visible_diffuse=False; o.visible_shadow=False; o.visible_transmission=False; o.visible_volume_scatter=False
E=1.5 if NIGHT else (3.4 if K=='5' else 4.6)
if VIEW=='thang':
    for x in(-2.0,-.55,.95,2.25): card(x,.34,E*.8); card(x+.30,.07,E*.8)
elif VIEW=='pc':
    for x in(-2.4,.4,3.6,6.9): card(x,.85,E); card(x+.75,.18,E)
else:
    for x in(-6,-3.2,-.4,2.4,5.2,8): card(x,1.0,E); card(x+.9,.22,E)
CAMS={'dc':((-1.15,-5.6,1.5),(0,-.09,3.05),36),'dcg':((-.95,-2.9,2.35),(.12,-.09,3.62),33),'logo':((-1.55,-1.75,2.35),(-2.02,-.09,3.12),40),'chu':((-2.75,-1.55,2.5),(-.6,-.09,3.12),30),'dv':((2.35,-2.1,2.45),(1.62,-.09,3.02),27)}
cd=bpy.data.cameras.new('c'); cam=bpy.data.objects.new('c',cd); sc.collection.objects.link(cam); sc.camera=cam
r=sc.render
if VIEW=='thang':
    cd.type='ORTHO'; cd.ortho_scale=5.10; cam.location=(0,-6,ZB+.3); cam.rotation_euler=(rad(90),0,0); r.resolution_x=RW; r.resolution_y=round(RW*.70/5.10)
    Mw=mat('tuong','#A9A39A',.85); box(-4,4,-.02,.1,0,6,Mw)
    if NIGHT: area((-2,-6,5),2,(100 if K=='1' else 150),(1,.80,.58),(rad(60),0,rad(-18)))
elif VIEW in CAMS:
    from mathutils import Vector
    l_,t_,f_=CAMS[VIEW]; cam.location=l_; cam.rotation_euler=(Vector(t_)-cam.location).to_track_quat('-Z','Y').to_euler(); cd.lens=f_; r.resolution_x=RW; r.resolution_y=RH
elif VIEW=='pan':
    cam.location=(-2.25,-6.3,1.62); yaw=rad(-15.5); cam.rotation_euler=(rad(90),0,yaw); cd.lens=39.5; cd.shift_y=.18; cd.shift_x=-.012; r.resolution_x=RW; r.resolution_y=RH
else:
    from mathutils import Vector
    tgt=Vector((1.66,YF,ZB+.30)); cam.location=(1.05,-2.15,ZB-.12); d=tgt-cam.location; cam.rotation_euler=d.to_track_quat('-Z','Y').to_euler(); cd.lens=46; r.resolution_x=RW; r.resolution_y=round(RW*.50)
sc.render.engine='CYCLES'; c=sc.cycles; c.device='CPU'; c.samples=SPP; c.use_adaptive_sampling=True; c.adaptive_threshold=.03; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=5; c.transparent_max_bounces=8; c.sample_clamp_indirect=4; c.caustics_reflective=False; c.caustics_refractive=False
sc.view_settings.view_transform='Standard'; sc.view_settings.exposure=0
r.image_settings.file_format='OPEN_EXR'; r.image_settings.color_depth='16'; r.filepath=OUTF; r.use_persistent_data=False
t=time.time(); bpy.ops.render.render(write_still=True); print('RENDER',K,MODE,VIEW,round(time.time()-t,1),'s')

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
Mal=mat('nhom','#C9CCD0',.32,.75); Mtr=mat('mattren','#DDE0E3',.3,.35,coat=.4); Mden=mat('den','#17181B',.45); Mcs=mat('caosu','#25262A',.6); Mgl=mat('giua','#8D9197',.35,.7)
MF={k:mat('m'+k,'#FFFFFF',.22,emit=(.07 if OFF else 1.0 if NIGHT else .50),light=(.01 if OFF else 2.6 if NIGHT else .5),tex=f'{HERE}/tx/{k}.png') for k in'ABCD'}
if not NIGHT or OFF:   # mat mica van an sang ngoai
    for k,m in MF.items():
        nt=m.node_tree; b=nt.nodes['Principled BSDF']; t=[n for n in nt.nodes if n.type=='TEX_IMAGE'][0]; nt.links.new(t.outputs[0],b.inputs['Base Color'])
HW,Z0,Z1=.40,.115,1.045
def quay(k,x,y,r,do='laptop'):
    g=G(x,y,r); h=HW; e=.018
    g.box(-h+.03,h-.03,-h+.03,h-.03,Z0+.02,Z1-.02,Mgl)
    for sx in(-1,1):
        for sy in(-1,1): g.box(*sorted((sx*h,sx*(h-e*1.6))),*sorted((sy*h,sy*(h-e*1.6))),Z0,Z1,Mal,.003); g.cyl(sx*(h-.09),sy*(h-.09),.045,.045,.032,Mcs,rot=(0,rad(90),0)); g.box(sx*(h-.09)-.025,sx*(h-.09)+.025,sy*(h-.09)-.03,sy*(h-.09)+.03,.075,Z0+.02,Mal,.004)
    for z0,z1 in((Z0,Z0+e),(Z1-e,Z1)):
        g.box(-h+.001,h-.001,-h+.001,-h+.03,z0,z1,Mal,.003); g.box(-h+.001,h-.001,h-.03,h-.001,z0,z1,Mal,.003); g.box(-h+.001,-h+.03,-h+.001,h-.001,z0,z1,Mal,.003); g.box(h-.03,h-.001,-h+.001,h-.001,z0,z1,Mal,.003)
    i=h-e*1.4; d=h-.006; a,b=Z0+e*.7,Z1-e*.7
    for q in((( -i,-d),(i,-d)),((d,-i),(d,i)),((i,d),(-i,d)),((-d,i),(-d,-i))): (x0,y0),(x1,y1)=q; g.quad([(x0,y0,a),(x1,y1,a),(x1,y1,b),(x0,y0,b)],MF[k])
    g.box(-h-.02,h+.02,-h-.02,h+.02,Z1,Z1+.028,Mtr,.006); T=Z1+.028
    if do=='laptop':
        g.box(-.19,.19,-.10,.15,T,T+.018,Mden,.005); s=g.box(-.19,.19,0,.010,0,.25,Mden,.004); s.location=(0,.15,T+.014); s.rotation_euler=(rad(-14),0,0)
        Ms=mat('man','#DCE9FF',.3,emit=.9 if NIGHT else .5,light=.8); p=g.quad([(.175,.0105,.015),(-.175,.0105,.015),(-.175,.0105,.235),(.175,.0105,.235)],Ms); p.location=(0,.15,T+.014); p.rotation_euler=(rad(-14),0,0)
    elif do in('ly','kem'):
        C=(('#FF9A1F','#E5263A','#79B82A','#FFC928') if do=='ly' else('#FFB3CB','#FFF0C2','#8A5A3C','#BFEBDD'))
        for n,c in enumerate(C):
            X=-.24+.16*n; Y=-.12+.05*(n%2); M=mat('ly'+c,c,.18,coat=.6); Mw=mat('nap','#F4F6F6',.12,coat=1)
            g.cyl(X,Y,T+.075,.034,.15,M,.046); g.cyl(X,Y,T+.155,.049,.012,Mw)
            if do=='ly': g.cyl(X+.008,Y,T+.215,.0055,.12,mat('oh','#E8323C',.4),rot=(0,rad(9),0),n=16)
            else: g.ball(X,Y,T+.178,.046,M,.8); g.ball(X+.006,Y,T+.222,.032,M,.85)
        g.box(.0,.30,.10,.26,T,T+.17,mat('hop','#F1E7D6',.5),.012)
    elif do=='to':
        for n,c in enumerate(('#FFD84A','#1E88E5','#E53935')):
            X=-.22+.20*n; g.box(X-.07,X+.07,.05,.075,T,T+.20,mat('to'+c,c,.4),.003); g.box(X-.055,X+.055,.045,.05,T+.12,T+.17,mat('tt','#FFFFFF',.5))
        g.box(-.24,.10,-.22,.0,T,T+.006,mat('bd','#CFE8D8',.6))
    if NIGHT and not OFF:
        q={'A':(1,.62,.76),'B':(1,.84,.35),'C':(.72,1,.94),'D':(.45,.78,1)}[k]
        l=light('AREA',(0,0,.10),7,q,.7); l.parent=g.e; l.rotation_euler=(0,0,0)
    return g
W=sc.world=bpy.data.worlds.new('w'); W.use_nodes=True; bg=W.node_tree.nodes['Background']
def nen(c1,c2,s=.6):
    m=bpy.data.materials.new('san'); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; br=nt.nodes.new('ShaderNodeTexBrick'); tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'],br.inputs['Vector']); br.offset=.5
    for k,v in(('Scale',1),('Brick Width',s),('Row Height',s),('Mortar Size',.005)): br.inputs[k].default_value=v
    br.inputs['Color1'].default_value=lin(c1); br.inputs['Color2'].default_value=lin(c2); br.inputs['Mortar'].default_value=lin('#2E2C2B'); nt.links.new(br.outputs['Color'],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.38
    nz=nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=26; nz.inputs['Detail'].default_value=8; nt.links.new(tc.outputs['Object'],nz.inputs['Vector']); bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.25; bp.inputs['Distance'].default_value=.006; nt.links.new(nz.outputs['Fac'],bp.inputs['Height']); nt.links.new(bp.outputs['Normal'],b.inputs['Normal'])
    G().box(-30,30,-20,30,-.05,0,m)
O=G()
def cho():   # cho dem / cho ngay
    nen('#6F6A67','#615C5A'); Msat=mat('sat','#1D1F22',.45,.3); Mbat=mat('bat','#F3EFE6',.8); Mtk=mat('ke','#E9E9E6',.5)
    if NIGHT: bg.inputs[0].default_value=(.10,.12,.22,1); bg.inputs[1].default_value=.12
    else: bg.inputs[0].default_value=(.70,.84,1,1); bg.inputs[1].default_value=.85; light('SUN',(0,0,9),3.0,(1,.95,.86),1.5,rot=(rad(44),0,rad(-35)))
    O.box(-14,14,-.62,-.56,0,.002,mat('vach','#C99A2E',.6))
    COL=['#E65A5A','#F2B134','#3FA7A0','#4F7CC4','#F4EFE6','#2C2F36','#E98FB0','#8AB85C','#C9A27A','#F07F3C']
    Mb=mat('bong','#FFE9C2',.4,emit=(3.2 if NIGHT else .9),light=(9 if NIGHT else 1)); Mhg={c:mat('h'+c,c,.7) for c in COL}
    for i,X in enumerate((-7.4,-4.4,-1.4,1.6,4.6,7.6)):   # day sap
        Y=3.4
        for dx in(-1.42,1.42): O.box(X+dx-.03,X+dx+.03,Y-1.0,Y-.94,0,2.75,Msat); 
        O.quad([(X-1.5,Y-1.35,2.45),(X+1.5,Y-1.35,2.45),(X+1.5,Y+1.0,3.05),(X-1.5,Y+1.0,3.05)],(mat('b%d'%i,('#D94B4B','#F3EFE6','#2F8F86','#F3EFE6','#E8A33A','#3C6FB5')[i],.8)))
        O.box(X-1.5,X+1.5,Y-1.36,Y-1.33,2.16,2.46,mat('d%d'%i,('#F3EFE6','#D94B4B','#F3EFE6','#2F8F86','#F3EFE6','#F3EFE6')[i],.8))
        O.box(X-1.5,X+1.5,Y+1.0,Y+1.05,0,3,mat('v%d'%i,'#CFC8BC' if i%2 else '#B9B2A8',.9))
        if i%2:   # ke hang
            for z in(.45,.95,1.45,1.95):
                O.box(X-1.3,X+1.3,Y+.45,Y+.95,z,z+.03,Mtk); x=X-1.25
                while x<X+1.15: w=random.uniform(.12,.24); O.box(x,x+w-.02,Y+.5,Y+.8,z+.03,z+.03+random.uniform(.16,.36),Mhg[random.choice(COL)],.01); x+=w
        else:      # sao quan ao
            for y in(Y+.2,Y+.75):
                O.box(X-1.3,X+1.3,y-.012,y+.012,1.86,1.885,Mal); x=X-1.25
                while x<X+1.2: O.box(x,x+.05,y-.20,y+.20,1.86-random.uniform(.62,.95),1.82,Mhg[random.choice(COL)],.012); x+=random.uniform(.075,.12)
        for dx in(-.8,.8): O.ball(X+dx,Y-.55,2.36,.062,Mb,1.15); O.cyl(X+dx,Y-.55,2.47,.03,.07,Mtk)
        light('AREA',(X,Y-.3,2.42),(14 if OFF else 48) if NIGHT else 14,(1,.84,.62),2.2,sy=1.0)
    for X in(-3.1,3.1):   # khung sat truoc
        O.box(X-.05,X+.05,1.15,1.25,0,3.1,Msat)
    O.box(-14,14,1.16,1.24,3.02,3.1,Msat); O.box(-14,14,-.9,-.84,3.25,3.3,Msat)
    for j in range(-13,14):   # day den
        X=j*.62; z=2.92-.16*math.cos(j*math.pi/2.5)**2; O.ball(X,1.2,z-.09,.05,Mb,1.2); O.cyl(X,1.2,z,.022,.06,Msat)
    if NIGHT: light('AREA',(-2.6,-3.4,3.4),72 if not OFF else 13,(1,.86,.68),2.4,to=(0,0,.6)); light('AREA',(3.6,-2.6,3.2),32 if not OFF else 7,(.72,.82,1),2,to=(0,0,.6))
def studio(c1,c2):
    bg.inputs[0].default_value=lin(c1); bg.inputs[1].default_value=.55; O.box(-30,30,-30,30,-.05,0,mat('sd',c2,.5)); light('AREA',(-2.5,-3,4),190,(1,.97,.92),3,to=(0,0,.5)); light('AREA',(3.2,-1.6,2.6),70,(.86,.92,1),2,to=(0,0,.6))
cams={ # vi tri, nhin toi, tieu cu, khau do, xoay
'A1':((-1.05,-3.55,1.42),(.02,0,.86),44,2.8),'A2':((.95,-3.3,1.18),(0,0,.80),42,2.8),'A3':((-.95,-1.75,1.30),(-.02,-.2,.86),30,5.6),'A4':((-1.15,-2.35,.24),(.0,0,.62),31,5.6),
'A5':((-1.35,-3.6,1.75),(0,0,.82),44,3.5),'B1':((1.15,-3.5,1.45),(0,0,.87),44,2.8),'B2':((-.95,-3.2,1.2),(0,0,.82),42,2.8),'B3':((.75,-2.0,1.72),(.02,-.1,1.02),30,5.6),'C1':((-.85,-1.95,1.28),(0,-.2,.88),28,5.6),'D1':((.80,-1.95,1.18),(.0,-.2,.86),28,5.6),
'pan':((0,-5.4,1.55),(0,0,1.02),50,4),'pan2':((0,-5.2,2.55),(0,.1,.78),48,4),'st':((-2.6,-4.2,2.5),(0,0,.62),66,11)}
if VIEW in('pan','pan2'):
    cho(); K='ABCD' if VIEW=='pan' else 'CADB'
    for i,k in enumerate(K): quay(k,-2.22+1.48*i,0,(-16,14,-12,18)[i] if VIEW=='pan' else (22,-20,24,-18)[i],{'A':'laptop','B':'ly','C':'kem','D':'to'}[k])
elif VIEW=='st': studio('#F4D9A8','#E9C98E'); quay('B',0,0,0,'ly')
else:
    cho(); k=VIEW[0]; quay(k,0,0,{'A1':-38,'A2':34,'A3':-40,'A4':-40,'A5':-36,'B1':38,'B2':-34,'B3':30,'C1':-36,'D1':36}[VIEW],{'A':'laptop','B':'ly','C':'kem','D':'to'}[k])
    if VIEW in('A1','A2','A5','B1','B2'): quay({'A':'D','B':'C'}[k],-2.35 if VIEW in('A2','B2') else 2.3,1.5,25,'to' if k=='A' else 'kem')
l_,t_,f_,ap=cams[VIEW]; cd=bpy.data.cameras.new('c'); cam=bpy.data.objects.new('c',cd); sc.collection.objects.link(cam); sc.camera=cam; cam.location=l_; cam.rotation_euler=(Vector(t_)-Vector(l_)).to_track_quat('-Z','Y').to_euler(); cd.lens=f_; cd.sensor_fit='VERTICAL' if RW>RH else 'AUTO'; cd.sensor_height=36
cd.shift_y={'A1':-.115,'A2':-.11,'A3':-.10,'A4':-.03,'A5':-.10,'B1':-.13,'B3':-.13,'C1':-.12,'D1':-.11,'pan':-.12,'pan2':-.05,'st':-.03}.get(VIEW,0); cd.dof.use_dof=True; cd.dof.aperture_fstop=ap; cd.dof.focus_distance=(Vector(t_)-Vector(l_)).length-.3
r=sc.render; r.resolution_x=RW; r.resolution_y=RH; r.engine='CYCLES'; c=sc.cycles; c.device='CPU'; c.samples=SPP; c.use_adaptive_sampling=True; c.adaptive_threshold=.03; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=5; c.sample_clamp_indirect=3; c.caustics_reflective=False; c.caustics_refractive=False
sc.view_settings.view_transform='Standard'; r.image_settings.file_format='OPEN_EXR'; r.image_settings.color_depth='16'; r.filepath=OUT
t=time.time(); bpy.ops.render.render(write_still=True); print('RENDER',VIEW,MODE,round(time.time()-t,1),'s')

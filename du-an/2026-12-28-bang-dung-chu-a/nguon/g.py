import bpy,math,sys
from mathutils import Vector,Matrix
a=sys.argv[sys.argv.index('--')+1:]; K,SPP,PC=a[0],int(a[1]),int(a[2]); WALL={'1':'#D9CBB2','2':'#7FA7A0','3':'#EFE6DA'}[K]
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
lin=lambda c:c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4
def mat(n,h,ro=.45):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*[lin(int(h[i:i+2],16)/255) for i in(1,3,5)],1); b.inputs['Roughness'].default_value=ro; return m
den=mat('den','#161616',.4); xanh=mat('xanh',{'1':'#0F4A33','2':'#1C1C1E','3':'#1C1C1E'}[K],.55); trong=mat('t','#222222',.6)
def tranh(f):
    m=mat(f,'#ffffff',.35); n=m.node_tree; t=n.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load('/tmp/claude-0/s/706593541384/scratchpad/chua/'+f); b=n.nodes['Principled BSDF']; b.inputs['Specular IOR Level'].default_value=.06; b.inputs['Roughness'].default_value=.7; n.links.new(t.outputs['Color'],b.inputs['Base Color']); return m
def hop(sx,sy,sz,M,m,bv=.004):
    bpy.ops.mesh.primitive_cube_add(size=1); o=bpy.context.object; o.data.transform(Matrix.Diagonal((sx,sy,sz,1))); o.matrix_world=M; o.data.materials.append(m)
    if bv: b=o.modifiers.new('b','BEVEL'); b.width=bv; b.segments=3
    return o
Tm=Matrix.Translation; R=Matrix.Rotation; TH=math.radians(8); H=1.25; Wd=.65; Z0=.09
def bang(x,y,q,f,g):   # bang chu A, f o phia truoc (-y)
    B=Tm((x,y,0))@R(math.radians(q),4,'Z')
    hop(.74,.62,.075,B@Tm((0,0,.0375)),den,.03)
    hop(.50,.20,.13,B@Tm((0,0,.14)),xanh,.02)
    for s,fi in((-1,f),(1,g)):
        d=H*math.sin(TH)+.022; P=B@Tm((0,s*d,Z0))@R(s*TH,4,'X')    # goc o day tam, truc z doc tam
        for sx in(-1,1): hop(.03,.03,H,P@Tm((sx*(Wd/2-.015),0,H/2)),den)
        for z in(.015,H-.015): hop(Wd,.03,.03,P@Tm((0,0,z)),den)
        hop(Wd-.05,.008,H-.05,P@Tm((0,0,H/2)),trong,0)
        if fi:
            me=bpy.data.meshes.new('p'); w,h=.30,.60; me.from_pydata([(-w,0,-h),(w,0,-h),(w,0,h),(-w,0,h)],[],[(0,1,2,3)]); uv=me.uv_layers.new()
            for i,c in enumerate([(0,0),(1,0),(1,1),(0,1)]): uv.data[i].uv=(c if s<0 else (1-c[0],c[1]))
            o=bpy.data.objects.new('p',me); sc.collection.objects.link(o); o.matrix_world=P@Tm((0,s*.0085,H/2)); me.materials.append(tranh(fi))
    for sx in(-1,1): hop(.012,.20,.012,B@Tm((sx*(Wd/2-.02),0,.62)),den,0)
V=a[3]; bang(0,0,{'truoc':30,'ben':90,'sau':214,'tren':-38}[V],f'{K}a.png',f'{K}b.png')
def pl(sz,loc,rot,m): bpy.ops.mesh.primitive_plane_add(size=sz,location=loc,rotation=rot); bpy.context.object.data.materials.append(m)
g=mat('nen','#A9A59D',.75); n=g.node_tree; br=n.nodes.new('ShaderNodeTexBrick'); tc=n.nodes.new('ShaderNodeTexCoord'); n.links.new(tc.outputs['Object'],br.inputs['Vector']); br.offset=0; br.inputs['Scale'].default_value=1; br.inputs['Brick Width'].default_value=.3; br.inputs['Row Height'].default_value=.3; br.inputs['Mortar Size'].default_value=.004
br.inputs['Color1'].default_value=(.42,.41,.39,1); br.inputs['Color2'].default_value=(.37,.36,.345,1); br.inputs['Mortar'].default_value=(.2,.19,.18,1); n.links.new(br.outputs['Color'],n.nodes['Principled BSDF'].inputs['Base Color'])
pl(14,(0,0,0),(0,0,0),g); pl(14,(0,1.3,0),(math.pi/2,0,0),mat('tuong',WALL,.85))
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.9,.95,1,1); w.node_tree.nodes['Background'].inputs[1].default_value=.5
def ar(loc,tg,sz,e):
    l=bpy.data.lights.new('l','AREA'); l.size=sz; l.energy=e; o=bpy.data.objects.new('l',l); sc.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(tg)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
ar((-1.6,-3.2,3.2),(0,0,.6),1.4,118); ar((3,-2,2.2),(0,0,.6),2,36)
c=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',c); sc.collection.objects.link(co); co.location=(0,-3.4,2.5) if V=='tren' else (0,-4.6,1.25 if V!='ben' else .85); c.lens=74; co.rotation_euler=(Vector((0,0,.64))-co.location).to_track_quat('-Z','Y').to_euler(); sc.camera=co
sc.render.engine='CYCLES'; sc.cycles.samples=SPP; sc.cycles.use_denoising=True; sc.render.resolution_x=1200; sc.render.resolution_y=1400; sc.render.resolution_percentage=PC; sc.view_settings.view_transform='Standard'; sc.cycles.max_bounces=5
sc.render.filepath=f'/tmp/claude-0/s/706593541384/scratchpad/chua/g{K}-{V}.png'; bpy.ops.render.render(write_still=True)

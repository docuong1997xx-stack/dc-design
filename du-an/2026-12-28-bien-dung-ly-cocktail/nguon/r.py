import bpy,json,math,sys
a=sys.argv[sys.argv.index('--')+1:]; SPP,PC=int(a[0]),int(a[1])
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
D=json.load(open('h.json')); x0,z0,x1,z1=D['b']; k=1460/(z1-z0)/1000; cx=(x0+x1)/2
lin=lambda c:c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4
def mat(n,h,ro=.35,coat=0):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*[lin(int(h[i:i+2],16)/255) for i in(1,3,5)],1); b.inputs['Roughness'].default_value=ro; b.inputs['Coat Weight'].default_value=coat; b.inputs['Coat Roughness'].default_value=.03; return m
def ext(n,P,y0,y1,m):  # y am = ra truoc
    cu=bpy.data.curves.new(n,'CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'
    for poly in P:
        for r in poly:
            s=cu.splines.new('POLY'); q=r[:-1]; s.points.add(len(q)-1)
            for p,(x,z) in zip(s.points,q): p.co=((x-cx)*k,(z-z0)*k+.04,0,1)
            s.use_cyclic_u=True
    cu.extrude=abs(y1-y0)/2; o=bpy.data.objects.new(n,cu); sc.collection.objects.link(o); o.rotation_euler=(math.pi/2,0,0); o.location=(0,(y0+y1)/2,0); cu.materials.append(m); return o
trang=mat('fomex','#F3F3F0',.55); ext('hong',D['de'],.12,.003,trang); ext('mat',D['de'],.003,0,mat('mica trang','#FFFFFF',.2,1))
for i,(n,P,h,t) in enumerate(D['lop']): ext(n,P,0,-.003,mat(n,h,.2,1))
bpy.ops.mesh.primitive_cube_add(size=1,location=((0-cx)*k,.06,.02)); o=bpy.context.object; o.scale=(.56,.36,.04); o.data.materials.append(mat('de','#1C1C1E',.4)); bv=o.modifiers.new('b','BEVEL'); bv.width=.004; bv.segments=3
def pl(sz,loc,rot,m): bpy.ops.mesh.primitive_plane_add(size=sz,location=loc,rotation=rot); bpy.context.object.data.materials.append(m); return bpy.context.object
f=pl(14,(0,0,0),(0,0,0),mat('nen','#A9A59D',.6)); n=f.data.materials[0].node_tree; b=n.nodes['Principled BSDF']; br=n.nodes.new('ShaderNodeTexBrick'); tc=n.nodes.new('ShaderNodeTexCoord'); n.links.new(tc.outputs['Object'],br.inputs['Vector']); br.offset=0; br.inputs['Scale'].default_value=1; br.inputs['Brick Width'].default_value=.6; br.inputs['Row Height'].default_value=.6; br.inputs['Mortar Size'].default_value=.004
br.inputs['Color1'].default_value=(.40,.38,.35,1); br.inputs['Color2'].default_value=(.36,.345,.32,1); br.inputs['Mortar'].default_value=(.2,.19,.18,1); n.links.new(br.outputs['Color'],b.inputs['Base Color'])
pl(14,(0,1.5,0),(math.pi/2,0,0),mat('tuong','#2F5A55',.8))
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.8,.9,1,1); w.node_tree.nodes['Background'].inputs[1].default_value=.55
def ar(loc,tg,sz,e):
    l=bpy.data.lights.new('l','AREA'); l.size=sz; l.energy=e; o=bpy.data.objects.new('l',l); sc.collection.objects.link(o); o.location=loc; from mathutils import Vector; o.rotation_euler=(Vector(tg)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
ar((-2.4,-2.6,3.4),(0,0,.7),1.3,165); ar((3,-1.5,2),(0,0,.8),2,50)
from mathutils import Vector
c=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',c); sc.collection.objects.link(co); co.location=(1.95,-3.4,1.2); c.lens=66; co.rotation_euler=(Vector((0.03,.05,.76))-co.location).to_track_quat('-Z','Y').to_euler(); sc.camera=co
sc.render.engine='CYCLES'; sc.cycles.samples=SPP; sc.cycles.use_denoising=True; sc.render.resolution_x=1200; sc.render.resolution_y=1700; sc.render.resolution_percentage=PC; sc.view_settings.view_transform='Standard'; sc.cycles.max_bounces=5
sc.render.filepath=sys.path[0]+'/3d.png' if 0 else '/tmp/claude-0/s/706593541384/scratchpad/cock/3d.png'; bpy.ops.render.render(write_still=True)

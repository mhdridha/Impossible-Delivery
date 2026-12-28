# Ray tracing satu gambar di Blender (pip install bpy). python3 alat/rt/render.py adegan lebar sampel keluar.png '{"key":400}'
import bpy,json,sys,time,math,os
from mathutils import Matrix,Vector
# python rt2.py adegan lebar sampel keluar.png '{"key":..}'
n,W,SPP,OUT=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];K=dict(key=420,rim=260,fill=1.0,sun=4.0,exp=.35,az=-50,el=42,kd=4.6,ks=2.2,raz=150,haze=0);K.update(json.loads(sys.argv[5]) if len(sys.argv)>5 else {})
J=json.load(open(f'/tmp/rt_{n}.json'));B=f'/tmp/rt_{n}.blend';t0=time.time()
if not os.path.exists(B):
    bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=f'/tmp/rt_{n}.glb',import_shading='SMOOTH')
    for m in bpy.data.materials:
        b=m.node_tree.nodes.get('Principled BSDF') if m.node_tree else None
        if not b:continue
        if m.name.startswith('nyala_'):b.inputs['Emission Strength'].default_value=6
    bpy.ops.wm.save_as_mainfile(filepath=B)
else:bpy.ops.wm.open_mainfile(filepath=B)
S=bpy.context.scene;R=Matrix(((1,0,0,0),(0,0,-1,0),(0,1,0,0),(0,0,0,1)));e=J['cam']['m'];M=R@Matrix([[e[c*4+r] for c in range(4)] for r in range(4)]);v=lambda a:Vector((a[0],-a[2],a[1]))
cd=bpy.data.cameras.new('c');c=bpy.data.objects.new('c',cd);S.collection.objects.link(c);c.matrix_world=M;cd.sensor_fit='VERTICAL';cd.angle=math.radians(J['cam']['f']);cd.clip_start=.02;S.camera=c;p=M.to_translation();H=v(K.get('hero') or J['hero']);cd.dof.use_dof=True;cd.dof.focus_distance=(H-p).length;cd.dof.aperture_fstop=K.get('f',4)
f=(H-p);f.z=0;f.normalize();rt=Vector((f.y,-f.x,0))
def arah(az,el):a=math.radians(az);q=f*math.cos(a)+rt*math.sin(a);return (q*math.cos(math.radians(el))+Vector((0,0,math.sin(math.radians(el))))).normalized()
def area(nm,az,el,d,sz,w,col):
    l=bpy.data.lights.new(nm,'AREA');l.shape='DISK';l.size=sz;l.energy=w;l.color=col;o=bpy.data.objects.new(nm,l);S.collection.objects.link(o);q=arah(az,el);o.location=H+q*d;o.rotation_euler=q.to_track_quat('Z','Y').to_euler();o.visible_camera=False;o.visible_glossy=True
# az dihitung dari arah pandang kamera: 0 = di belakang tokoh, 90 = kanan layar, 180 = di belakang kamera
area('utama',180+K['az'],K['el'],K['kd'],K['ks'],K['key'],(1,.87,.70));area('pinggir',K['raz']-180,48,4.2,1.4,K['rim'],(1,.95,.88))
L=bpy.data.lights.new('s','SUN');L.energy=K['sun'];L.angle=math.radians(1.2);L.color=(1,.84,.62);lo=bpy.data.objects.new('s',L);S.collection.objects.link(lo);d=v(J['sun']).normalized();lo.rotation_euler=d.to_track_quat('Z','Y').to_euler()
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;nt=w.node_tree;bg=nt.nodes['Background'];g=nt.nodes.new('ShaderNodeValToRGB');tc=nt.nodes.new('ShaderNodeTexCoord');sp=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(tc.outputs['Generated'],sp.inputs[0]);nt.links.new(sp.outputs['Z'],g.inputs[0]);nt.links.new(g.outputs[0],bg.inputs[0]);r=g.color_ramp;r.elements[0].position=0;r.elements[0].color=(.78,.86,1,1);r.elements[1].position=.75;r.elements[1].color=(.12,.36,.88,1);bg.inputs[1].default_value=K['fill']
S.render.engine='CYCLES';S.cycles.device='CPU';S.cycles.samples=SPP;S.cycles.use_denoising=True;S.cycles.max_bounces=6;S.cycles.use_adaptive_sampling=True;S.cycles.adaptive_threshold=.03
S.render.resolution_x=W;S.render.resolution_y=W*16//9;S.render.resolution_percentage=100;S.render.image_settings.file_format='PNG';S.render.filepath=OUT;S.view_settings.view_transform='Khronos PBR Neutral';S.view_settings.exposure=K['exp'];t1=time.time();bpy.ops.render.render(write_still=True);print(n,OUT,'render',round(time.time()-t1),'detik',flush=True)

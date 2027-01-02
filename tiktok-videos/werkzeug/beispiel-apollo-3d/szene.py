import bpy,math,random,sys,os
from mathutils import Vector as V, Euler
TEX='/home/claude/v3d/tex/';NA='/home/claude/v3d/nasa/3D Models/'
def reset(stars=1.0):
    bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;n=w.node_tree;bg=n.nodes.get('Background') or n.nodes.new('ShaderNodeBackground')
    if not n.nodes.get('World Output'):
        o=n.nodes.new('ShaderNodeOutputWorld');n.links.new(bg.outputs[0],o.inputs[0])
    bg.inputs[0].default_value=(0,0,0,1)
    if stars:
        tc=n.nodes.new('ShaderNodeTexCoord');vo=n.nodes.new('ShaderNodeTexVoronoi');vo.inputs['Scale'].default_value=90
        r=n.nodes.new('ShaderNodeMapRange');r.inputs[1].default_value=.0;r.inputs[2].default_value=.07;r.inputs[3].default_value=1;r.inputs[4].default_value=0
        sp=n.nodes.new('ShaderNodeSeparateColor');pw=n.nodes.new('ShaderNodeMath');pw.operation='POWER';pw.inputs[1].default_value=7
        mu=n.nodes.new('ShaderNodeMath');mu.operation='MULTIPLY';m2=n.nodes.new('ShaderNodeMath');m2.operation='MULTIPLY';m2.inputs[1].default_value=5*stars
        L=n.links.new;L(tc.outputs['Generated'],vo.inputs['Vector']);L(vo.outputs['Distance'],r.inputs[0]);L(vo.outputs['Color'],sp.inputs[0]);L(sp.outputs[0],pw.inputs[0]);L(pw.outputs[0],mu.inputs[0]);L(r.outputs[0],mu.inputs[1]);L(mu.outputs[0],m2.inputs[0])
        bg.inputs[0].default_value=(.85,.92,1,1);L(m2.outputs[0],bg.inputs[1])
    s.render.engine='CYCLES';c=s.cycles;c.device='CPU';c.samples=int(os.environ.get('SPP','20'));c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.use_adaptive_sampling=True;c.adaptive_threshold=.05;c.max_bounces=4;c.diffuse_bounces=2;c.glossy_bounces=3;c.transparent_max_bounces=12;c.volume_bounces=0;c.caustics_reflective=False;c.caustics_refractive=False
    s.render.use_persistent_data=True;s.render.resolution_x=720;s.render.resolution_y=1280;s.render.resolution_percentage=int(os.environ.get('PCT','100'));s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=95
    s.view_settings.view_transform='AgX'
    try:s.view_settings.look='AgX - Medium High Contrast'
    except Exception:pass
    return s
def mat(name,col=(.8,.8,.8),rough=.5,metal=0,emit=None,es=0,alpha=1):
    m=bpy.data.materials.new(name);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal;b.inputs['Alpha'].default_value=alpha
    if emit:b.inputs['Emission Color'].default_value=(*emit,1);b.inputs['Emission Strength'].default_value=es
    return m
def bump(m,scale=8,strength=.4,detail=6,dist=.05,knitter=False):
    n=m.node_tree;b=n.nodes['Principled BSDF'];tc=n.nodes.new('ShaderNodeTexCoord')
    if knitter:
        t=n.nodes.new('ShaderNodeTexVoronoi');t.feature='F1';t.inputs['Scale'].default_value=scale;out=t.outputs['Distance']
        no=n.nodes.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=scale*.7;mx=n.nodes.new('ShaderNodeVectorMath');mx.operation='ADD';n.links.new(tc.outputs['Object'],no.inputs['Vector']);n.links.new(tc.outputs['Object'],mx.inputs[0]);n.links.new(no.outputs['Color'],mx.inputs[1]);n.links.new(mx.outputs[0],t.inputs['Vector'])
    else:
        t=n.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=scale;t.inputs['Detail'].default_value=detail;out=t.outputs[0];n.links.new(tc.outputs['Object'],t.inputs['Vector'])
    bu=n.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=strength;bu.inputs['Distance'].default_value=dist;n.links.new(out,bu.inputs['Height']);n.links.new(bu.outputs[0],b.inputs['Normal'])
def sun(d,e=4,ang=.6,c=(1,.97,.92)):
    l=bpy.data.lights.new('sun','SUN');l.energy=e;l.angle=math.radians(ang);l.color=c;o=bpy.data.objects.new('sun',l);bpy.context.collection.objects.link(o);o.rotation_euler=(-V(d)).to_track_quat('-Z','Y').to_euler();return o
def punkt(p,e,c=(1,.6,.3),r=.3):
    l=bpy.data.lights.new('p','POINT');l.energy=e;l.color=c;l.shadow_soft_size=r;o=bpy.data.objects.new('p',l);bpy.context.collection.objects.link(o);o.location=p;return o
def leer(name='e'):
    o=bpy.data.objects.new(name,None);bpy.context.collection.objects.link(o);return o
def kam(lens=40):
    c=bpy.data.cameras.new('c');c.lens=lens;c.clip_end=50000;c.clip_start=.02;c.sensor_fit='HORIZONTAL';c.sensor_width=24;o=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(o);bpy.context.scene.camera=o;return o
def blick(o,pos,ziel,roll=0):
    o.location=pos;q=(V(ziel)-V(pos)).to_track_quat('-Z','Y').to_euler();o.rotation_euler=q;o.rotation_euler.rotate_axis('Z',roll)
def kugel(r,p,seg=128,name='k'):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=p,segments=seg,ring_count=seg//2);o=bpy.context.object;o.name=name;bpy.ops.object.shade_smooth();return o
def bild(n,f,noncol=False):
    t=n.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(f)
    if noncol:t.image.colorspace_settings.name='Non-Color'
    return t
def erde(r,p,rot=(0.3,0,0),atmo=.9):
    o=kugel(r,p,160,'erde');o.rotation_euler=rot;m=mat('erde',(1,1,1),.6);n=m.node_tree;b=n.nodes['Principled BSDF'];L=n.links.new
    d=bild(n,TEX+'earth_day_4096.jpg');a=bild(n,TEX+'earth_bump_roughness_clouds_4096.jpg',True);s=n.nodes.new('ShaderNodeSeparateColor');L(a.outputs[0],s.inputs[0])
    mr=n.nodes.new('ShaderNodeMapRange');mr.inputs[1].default_value=.25;mr.inputs[2].default_value=.95;L(s.outputs[2],mr.inputs[0])
    mx=n.nodes.new('ShaderNodeMix');mx.data_type='RGBA';L(mr.outputs[0],mx.inputs[0]);L(d.outputs[0],mx.inputs[6]);mx.inputs[7].default_value=(.92,.94,.97,1);L(mx.outputs[2],b.inputs['Base Color'])
    ro=n.nodes.new('ShaderNodeMapRange');ro.inputs[3].default_value=.32;ro.inputs[4].default_value=.9;L(s.outputs[1],ro.inputs[0]);L(ro.outputs[0],b.inputs['Roughness'])
    lw=n.nodes.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.22;o.data.materials.append(m)
    # Atmosphaere: duenne Huelle, blau am Rand, nur auf der Tagseite (diffus + streuend)
    h=kugel(r*1.018,p,128,'atmo');am=bpy.data.materials.new('atmo');am.use_nodes=True;k=am.node_tree;k.nodes.clear();out=k.nodes.new('ShaderNodeOutputMaterial');tr=k.nodes.new('ShaderNodeBsdfTransparent');df=k.nodes.new('ShaderNodeBsdfDiffuse');df.inputs[0].default_value=(.25,.55,1,1);mi=k.nodes.new('ShaderNodeMixShader');l2=k.nodes.new('ShaderNodeLayerWeight');l2.inputs[0].default_value=.35;po=k.nodes.new('ShaderNodeMath');po.operation='POWER';po.inputs[1].default_value=2.6;mu=k.nodes.new('ShaderNodeMath');mu.operation='MULTIPLY';mu.inputs[1].default_value=atmo
    K=k.links.new;K(l2.outputs['Facing'],po.inputs[0]);K(po.outputs[0],mu.inputs[0]);K(mu.outputs[0],mi.inputs[0]);K(tr.outputs[0],mi.inputs[1]);K(df.outputs[0],mi.inputs[2]);K(mi.outputs[0],out.inputs[0]);h.data.materials.append(am);h.visible_shadow=False
    return o
def mond(r,p,rot=(0,0,0),nah=False):
    o=kugel(r,p,256 if nah else 128,'mond');o.rotation_euler=rot;m=mat('mond',(1,1,1),.95);n=m.node_tree;b=n.nodes['Principled BSDF'];L=n.links.new;t=bild(n,TEX+'moon_1024.jpg');t.interpolation='Cubic'
    tc=n.nodes.new('ShaderNodeTexCoord');hs=[]
    for sc,st in(((16,1.),(44,.5),(130,.2)) if nah else ((9,1.),(24,.5),(70,.25))):
        v=n.nodes.new('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=sc;v.feature='F1';no=n.nodes.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=sc*.9;no.inputs['Detail'].default_value=3
        ad=n.nodes.new('ShaderNodeVectorMath');ad.operation='MULTIPLY_ADD';ad.inputs[1].default_value=(.45/sc,)*3;L(no.outputs['Color'],ad.inputs[0]);L(tc.outputs['Generated'],ad.inputs[2]);L(tc.outputs['Generated'],no.inputs['Vector']);L(ad.outputs[0],v.inputs['Vector'])
        cr=n.nodes.new('ShaderNodeValToRGB');e=cr.color_ramp.elements;e[0].position=0;e[0].color=(.12,)*3+(1,);e[1].position=.55;e[1].color=(.5,)*3+(1,)
        for ps,va in((.2,.16),(.3,.62),(.36,.56)):x=e.new(ps);x.color=(va,)*3+(1,)
        L(v.outputs['Distance'],cr.inputs[0]);mu=n.nodes.new('ShaderNodeMath');mu.operation='MULTIPLY';mu.inputs[1].default_value=st;L(cr.outputs[0],mu.inputs[0]);hs.append(mu.outputs[0])
    a=hs[0]
    for h in hs[1:]:
        s=n.nodes.new('ShaderNodeMath');L(a,s.inputs[0]);L(h,s.inputs[1]);a=s.outputs[0]
    bu=n.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.85;bu.inputs['Distance'].default_value=r*.012;L(a,bu.inputs['Height']);L(bu.outputs[0],b.inputs['Normal'])
    hs_=n.nodes.new('ShaderNodeHueSaturation');hs_.inputs['Value'].default_value=.72;hs_.inputs['Saturation'].default_value=.4;L(t.outputs[0],hs_.inputs['Color']);L(hs_.outputs[0],b.inputs['Base Color']);o.data.materials.append(m);return o
def lade(f):
    alt=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=f);neu=[o for o in bpy.data.objects if o not in alt];return neu
def schoen():
    for m in bpy.data.materials:
        b=m.node_tree and m.node_tree.nodes.get('Principled BSDF')
        if b and m.users:b.inputs['Roughness'].default_value=.42
# --- CSM selber gebaut, entlang +X, Nase bei x=0, Service-Modul nach hinten (-X). Radius 1.95
def zyl(r,l,p,m,ax='X',v=96,r2=None):
    if r2 is None:bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=l,location=p,vertices=v)
    else:bpy.ops.mesh.primitive_cone_add(radius1=r,radius2=r2,depth=l,location=p,vertices=v,end_fill_type='NGON')
    o=bpy.context.object
    if ax=='X':o.rotation_euler=(0,math.pi/2,0)
    if ax=='Y':o.rotation_euler=(math.pi/2,0,0)
    bpy.ops.object.shade_auto_smooth(angle=.6) if hasattr(bpy.ops.object,'shade_auto_smooth') else None
    o.data.materials.append(m);return o
def box(s,p,m,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1,location=p,rotation=rot);o=bpy.context.object;o.scale=s;o.data.materials.append(m);return o
def streifen(m,sc,st=.25):  # Blechfugen entlang des Umfangs
    n=m.node_tree;b=n.nodes['Principled BSDF'];tc=n.nodes.new('ShaderNodeTexCoord');br=n.nodes.new('ShaderNodeTexNoise');br.inputs['Scale'].default_value=sc;br.inputs['Detail'].default_value=8;rr=n.nodes.new('ShaderNodeMapRange');rr.inputs[3].default_value=b.inputs['Roughness'].default_value-.1;rr.inputs[4].default_value=b.inputs['Roughness'].default_value+.18;n.links.new(tc.outputs['Object'],br.inputs['Vector']);n.links.new(br.outputs[0],rr.inputs[0]);n.links.new(rr.outputs[0],b.inputs['Roughness']);bu=n.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=st;bu.inputs['Distance'].default_value=.02;n.links.new(br.outputs[0],bu.inputs['Height']);n.links.new(bu.outputs[0],b.inputs['Normal'])
def csm(kaputt=False,nur_kapsel=False):
    wur=leer('csm');alt=set(bpy.data.objects)
    alu=mat('alu',(.78,.8,.83),.34,.85);streifen(alu,3);weiss=mat('weiss',(.82,.83,.84),.45,.1);streifen(weiss,5);folie=mat('folie',(.72,.74,.78),.2,1);bump(folie,7,.5,knitter=True,dist=.06);dk=mat('dunkel',(.03,.032,.036),.5,.4);duse=mat('duse',(.16,.15,.15),.38,.9);fuge=mat('fuge',(.1,.1,.11),.6,.3);glas=mat('glas',(.01,.01,.015),.05,.2)
    R=1.95
    zyl(R,3.3,(-1.95,0,0),folie,r2=.42)                     # Kommandokapsel
    zyl(.42,.5,(-.1,0,0),alu);zyl(R*1.005,.16,(-3.66,0,0),weiss)
    for a in(.35,-.35,1.5,-1.5):
        o=box((.34,.3,.05),(-1.75,math.sin(a)*1.13,math.cos(a)*1.13),glas,(0,0,0));o.rotation_euler=(-a,0,0);o.rotation_euler.rotate_axis('Y',.44)
    if not nur_kapsel:
        zyl(R,7.4,(-7.45,0,0),alu);zyl(R*1.004,.5,(-4.05,0,0),weiss)
        for x in(-4.32,-6.2,-8.6,-11.1):zyl(R*1.006,.05,(x,0,0),fuge)
        for i in range(6):
            a=i*math.pi/3+.3;o=box((6.8,.05,.03),(-7.7,math.sin(a)*R,math.cos(a)*R),fuge);o.rotation_euler=(-a,0,0)
        for i in(1,4):  # helle Radiatoren
            a=i*math.pi/3+.3+math.pi/6
            for k in range(5):
                q=a+(k-2)*.17;o=box((3.2,.3,.03),(-9.1,math.sin(q)*R,math.cos(q)*R),weiss);o.rotation_euler=(-q,0,0)
        for i in range(4):  # Steuerduesen
            a=i*math.pi/2+.78;y,z=math.sin(a),math.cos(a);o=box((.75,.55,.16),(-5.3,y*(R+.06),z*(R+.06)),weiss);o.rotation_euler=(-a,0,0)
            for dx,t in((.45,0),(-.45,0),(0,.33),(0,-.33)):
                p=V((-5.3+dx,y*(R+.22)+t*z,z*(R+.22)-t*y));bpy.ops.mesh.primitive_cone_add(radius1=.15,radius2=.05,depth=.36,location=p,vertices=24);o=bpy.context.object;d=V((dx,0,0)) if dx else V((0,t*z,-t*y));o.rotation_euler=(-d).to_track_quat('Z','Y').to_euler();o.data.materials.append(duse)
        zyl(R*.97,.1,(-11.18,0,0),dk)
        # Haupttriebwerk als offene Glocke
        pr=[(0,.45),(.3,.42),(.8,.7),(1.5,1.0),(2.3,1.2),(2.9,1.28)];vs=[];fs=[];N=64
        for x,r in pr:
            for i in range(N):vs.append((-11.2-x,r*math.cos(i/N*2*math.pi),r*math.sin(i/N*2*math.pi)))
        for j in range(len(pr)-1):
            for i in range(N):fs.append((j*N+i,j*N+(i+1)%N,(j+1)*N+(i+1)%N,(j+1)*N+i))
        me=bpy.data.meshes.new('g');me.from_pydata(vs,[],fs);me.shade_smooth();o=bpy.data.objects.new('g',me);bpy.context.collection.objects.link(o);o.data.materials.append(duse)
        for i in range(4):  # Antenne
            bpy.ops.mesh.primitive_uv_sphere_add(radius=.42,segments=32,ring_count=16,location=(-11.3+(i%2)*.8,-R-.55-(i//2)*.8,-R*.55));o=bpy.context.object;o.scale=(1,.25,1);o.data.materials.append(weiss)
        st=zyl(.05,1.5,(-10.9,-R-.3,-R*.45),alu,'Y')
        if kaputt:
            a=.3+math.pi/6
            o=box((6.6,1.75,.3),(-7.7,math.sin(a)*(R-.02),math.cos(a)*(R-.02)),dk);o.rotation_euler=(-a,0,0)
            rg=random.Random(3);br=mat('braun',(.09,.05,.03),.8);gold=mat('goldf',(.8,.5,.16),.25,1);bump(gold,9,.8,knitter=True)
            for k in range(70):
                x=-4.7-rg.random()*6;q=a+(rg.random()-.5)*.8;h=R+.1+rg.random()*.14;o=box((.1+rg.random()*.6,.06+rg.random()*.25,.05+rg.random()*.16),(x,math.sin(q)*h,math.cos(q)*h),rg.choice([dk,br,gold,alu,folie]),(rg.random()*3,rg.random()*3,rg.random()*3))
            for x in(-5.9,-7.5,-9.4):
                bpy.ops.mesh.primitive_uv_sphere_add(radius=.52,location=(x,math.sin(a)*(R-.25),math.cos(a)*(R-.25)),segments=40,ring_count=20);bpy.ops.object.shade_smooth();bpy.context.object.data.materials.append(rg.choice([alu,gold]))
    for o in set(bpy.data.objects)-alt:
        if o.parent is None:o.parent=wur
    return wur
def lm():
    neu=lade('/home/claude/v3d/lm.glb');wur=leer('lm')
    bpy.context.view_layer.update()
    c=[o.matrix_world@V(k) for o in neu if o.type=='MESH' for k in o.bound_box];mn=V([min(p[i] for p in c) for i in range(3)]);mx=V([max(p[i] for p in c) for i in range(3)])
    k=9.0/(mx-mn).z;z=leer('z');z.parent=wur
    for o in neu:
        if o.parent is None:o.parent=z
    z.scale=(k,)*3;z.location=-(mn+mx)/2*k
    for m in {s.material for o in neu if o.type=='MESH' for s in o.material_slots if s.material}:
        b=m.node_tree.nodes.get('Principled BSDF');c=b.inputs['Base Color'].default_value
        gelb=c[0]>.45 and c[2]<.35 and not b.inputs['Base Color'].is_linked
        if gelb:b.inputs['Base Color'].default_value=(.95,.56,.14,1);b.inputs['Metallic'].default_value=1;b.inputs['Roughness'].default_value=.24;bump(m,4,.9,knitter=True,dist=.25)
        elif not b.inputs['Normal'].is_linked:b.inputs['Roughness'].default_value=.4;b.inputs['Metallic'].default_value=.35 if c[0]>.25 else .1;bump(m,2.2,.45,knitter=True,dist=.12)
    return wur
def duo(kaputt=False):  # Mondfaehre an der Kapselspitze, beide auf einer Achse
    w=leer('duo');a=csm(kaputt);a.parent=w;b=lm();b.rotation_euler=(0,-math.pi/2,0);b.location=(4.3,0,0);b.parent=w;return w
def render(shot,aufbau,t0,t1,fps,out,s=None):
    os.makedirs(out,exist_ok=True)
def still(f):
    s=bpy.context.scene;s.render.filepath=f;bpy.ops.render.render(write_still=True)

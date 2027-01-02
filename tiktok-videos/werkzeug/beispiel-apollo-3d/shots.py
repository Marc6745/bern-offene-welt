import sys,time,json;sys.path.insert(0,'/home/claude/v3d')
from szene import *
from bpy_extras.object_utils import world_to_camera_view as wcv
E=lambda t,a,b:max(0,min(1,(t-a)/(b-a)));sm=lambda x:x*x*(3-2*x);L=lambda a,b,u:a+(b-a)*u
def VL(a,b,u):return V(a).lerp(V(b),u)
def himmel(hoehe=28,rot=2.2,st=.32,dust=1.0):
    w=bpy.context.scene.world.node_tree;w.nodes.clear();o=w.nodes.new('ShaderNodeOutputWorld');b=w.nodes.new('ShaderNodeBackground');s=w.nodes.new('ShaderNodeTexSky');
    for k,v in(('sun_elevation',math.radians(hoehe)),('sun_rotation',rot),('sun_disc',False),('altitude',300.),('dust_density',dust),('aerosol_density',dust)):
        try:setattr(s,k,v)
        except Exception:pass
    b.inputs[1].default_value=st;w.links.new(s.outputs[0],b.inputs[0]);w.links.new(b.outputs[0],o.inputs[0])
def A():
    reset();w=duo(False);erde(34,(-46,250,58),(.5,0,2.2));sun((-.5,-1,.55),5);c=kam(28)
    def f(t):
        w.rotation_euler=(.9+t*.05,.1,.42+t*.02);blick(c,VL((9,-34,-3),(3,-24,-1),sm(E(t,0,5))),(-3,0,2.5),.05);return {'sm':V((-7,0,1.9))@w.matrix_world.to_3x3().transposed() if False else w.matrix_world@V((-7.5,-.6,1.9))}
    return f,0,5.1,4
def B():
    reset(0);himmel(24,2.6,.24);sun((-.6,-.7,.5),4.2,.6);neu=lade(NA+'Saturn V/Saturn V.glb');z=leer('sat');bpy.context.view_layer.update()
    for o in neu:
        if o.parent is None:o.parent=z
    bpy.context.view_layer.update();c0=[o.matrix_world@V(k) for o in neu if o.type=='MESH' for k in o.bound_box];mn=[min(p[i] for p in c0) for i in range(3)];mx=[max(p[i] for p in c0) for i in range(3)];print('SAT',mn,mx)
    k=40/(max(mx[i]-mn[i] for i in range(3)));z.scale=(k,)*3;schoen();c=kam(30)
    zb=z.location.z
    em=bpy.data.materials.new('fl');em.use_nodes=True;n=em.node_tree;n.nodes.clear();o_=n.nodes.new('ShaderNodeOutputMaterial');e=n.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(1,.5,.16,1);e.inputs[1].default_value=26;tr=n.nodes.new('ShaderNodeBsdfTransparent');mi=n.nodes.new('ShaderNodeMixShader');lw=n.nodes.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.4;n.links.new(lw.outputs['Facing'],mi.inputs[0]);n.links.new(e.outputs[0],mi.inputs[1]);n.links.new(tr.outputs[0],mi.inputs[2]);n.links.new(mi.outputs[0],o_.inputs[0])
    fl=zyl(.5,26,(0,0,-13.2),em,'Z',48,r2=1.9);fl.hide_render=True;li=punkt((0,0,-4),60000,(1,.55,.25),2)
    def f(t):
        u=E(t,5.0,7.5);h=6+34*u**1.5;z.location=(0,0,h);fl.location=(0,0,h-33);li.location=(0,-5,h-24);blick(c,(20,-62,-4),(0,0,h-9),.03);bpy.context.view_layer.update();lo=min((o.matrix_world@V(k)).z for o in neu if o.type=='MESH' for k in o.bound_box);li.location=(0,-3,lo-3);return {'duse':V((0,0,lo)),'tief':V((0,0,lo-40))}
    return f,5.0,7.5,8
def B2():
    reset();w=duo(False);mond(38,(60,250,70),(0,0,1.2));sun((-.75,-.85,.45),5);c=kam(32)
    def f(t):
        u=E(t,7.3,9.4);w.rotation_euler=(.9,.0,1.15);w.location=V((-4,-6+u*10,-4+u*3));blick(c,(-9,-34,-6),(4,20,6));return {}
    return f,7.3,9.5,4
def D1():
    global heil,kap
    reset();a=csm(False);b=csm(True);erde(16,(120,300,-70));sun((-.55,-.8,.75),4.6);c=kam(36);rg=random.Random(5);alu=bpy.data.materials['alu'];fo=bpy.data.materials['folie'];tr=[]
    for i in range(46):
        s=(3.2,1.5,.06) if i==0 else (.08+rg.random()*.5,.06+rg.random()*.3,.03+rg.random()*.08);o=box(s,(0,0,0),rg.choice([alu,fo]));d=V((rg.gauss(0,.5),rg.gauss(-.55,.45),rg.gauss(.95,.35)))*(2.3+rg.random()*6);tr.append((o,V((-7.7+rg.uniform(-2.6,2.6),-.9,1.9)),d if i else V((-.4,-1.5,3.2)),V((rg.uniform(-4,4),rg.uniform(-4,4),rg.uniform(-4,4)))))
    li=punkt((-7.5,-2.5,4.2),0,(1,.72,.4),.8);kid=lambda w:[o for o in bpy.data.objects if o.parent==w]
    ka,kb=kid(a),kid(b)
    def f(t):
        h=t-11.38;k=h>0
        for o in ka:o.hide_render=k
        for o in kb:o.hide_render=not k
        r=(1.0+(h*.10 if k else 0),0,-.28-(h*.05 if k else 0));a.rotation_euler=r;b.rotation_euler=r;li.data.energy=26000*math.exp(-h*3.2) if k else 0
        for o,p,d,q in tr:o.hide_render=not k;o.location=p+d*max(0,h)*1.15;o.rotation_euler=q*max(0,h)
        blick(c,VL((-3,-20,4.5),(-4.5,-17,5.5),E(t,9.3,12.3)),(-6.6,0,.9));return {'sm':V((-7.6,-1.2,2.1))}
    return f,9.3,12.25,6
def D2():
    reset();w=duo(True);erde(15,(-60,300,-52));sun((-.75,-.45,.6),4.6);c=kam(32)
    def f(t):
        u=t-12.2;w.rotation_euler=(1.0+u*.16,.25+u*.05,-.5+u*.07);blick(c,VL((-4,-33,6),(-4,-37,7),E(t,12.2,14.5)),(-3.5,0,1));bpy.context.view_layer.update();return {'sm':w.matrix_world@V((-7.6,-.9,2.0)),'weg':w.matrix_world@V((-9,-6,10))}
    return f,12.15,14.5,4
def F_E():
    reset();w=duo(True);erde(13,(-95,300,64),(.3,0,1));sun((-.8,-.62,.28),4.8);c=kam(34);punkt((9,-9,6),500,(.5,.65,1),2)
    def f(t):
        u=sm(E(t,14.3,20.6));w.rotation_euler=(.55,0,-.55+u*.22);a=L(-1.25,-1.9,u);z=V((5.0,-3.2,0));blick(c,z+V((math.cos(a)*23,math.sin(a)*23,L(1,5,u))),z+V((-.6,0,.4)));return {}
    return f,14.3,20.6,3
def M():
    reset();mond(400,(0,0,-412),(1.1,.3,.5),True);w=duo(True);e=erde(20,(40,620,104),(.4,0,.6));sun((-.9,-.3,.4),4.8);c=kam(26);punkt((-14,-22,16),14000,(.75,.85,1),4)
    def f(t):
        u=E(t,20.3,26.4);y=L(-10,34,u);w.location=(L(-3,3,u),y,L(4,7,u));w.rotation_euler=(.5,0,1.25);blick(c,(L(7,-4,u),y-31,L(9,12,u)),(L(0,3,u),y+10,L(-2,9,u)),L(.06,-.03,u));return {}
    return f,20.3,26.4,4
def G():
    s=reset(0);b=bpy.context.scene.world.node_tree.nodes['Background'];b.inputs[0].default_value=(.02,.03,.05,1)
    ti=mat('tisch',(.10,.11,.125),.42,.5);bump(ti,30,.12);bpy.ops.mesh.primitive_plane_add(size=60);bpy.context.object.data.materials.append(ti)
    tape=mat('tape',(.62,.64,.67),.33,.55);bump(tape,60,.25,dist=.02);kar=mat('karton',(.50,.33,.17),.85);bump(kar,40,.3,dist=.01);inn=mat('inn',(.45,.28,.14),.9)
    import bmesh
    def ring(r0,r1,h,p,m,rot):
        me=bpy.data.meshes.new('r');N=128;vs=[];fs=[]
        for i in range(N):
            a=i/N*2*math.pi
            for r,z in((r1,-h/2),(r1,h/2),(r0,h/2),(r0,-h/2)):vs.append((r*math.cos(a),r*math.sin(a),z))
        for i in range(N):
            for j in range(4):fs.append((i*4+j,((i+1)%N)*4+j,((i+1)%N)*4+(j+1)%4,i*4+(j+1)%4))
        me.from_pydata(vs,[],fs);o=bpy.data.objects.new('r',me);bpy.context.collection.objects.link(o);o.data.materials.append(m);o.location=p;o.rotation_euler=rot;bv=o.modifiers.new('b','BEVEL');bv.width=.03;bv.segments=3;me.shade_smooth();return o
    ring(.95,1.75,1.15,(1.9,-.3,1.76),tape,(1.45,.0,.55));ring(.86,.97,1.17,(1.9,-.3,1.76),kar,(1.45,0,.55))
    can=mat('kanister',(.55,.6,.56),.4,.6);streifen(can,4);bo=box((3.2,2.5,2.5),(-1.7,.9,1.26),can,(0,0,.32));bv=bo.modifiers.new('b','BEVEL');bv.width=.08;bv.segments=4
    gi=mat('gitter',(.05,.05,.055),.5,.6)
    for i in range(9):
        for j in range(7):zyl(.1,.05,V((-1.7,.9,2.53))+V((-1.2+i*.3,-.9+j*.3,0)).cross(V((0,0,0)))+(Euler((0,0,.32)).to_matrix()@V((-1.2+i*.3,-.9+j*.3,0))),gi,'Z',16)
    k=box((2.9,1.9,.06),(-.1,-2.1,.05),kar,(0,0,-.25))
    cu=bpy.data.curves.new('h','CURVE');cu.dimensions='3D';cu.bevel_depth=.3;cu.bevel_resolution=8;sp=cu.splines.new('NURBS');pts=[(-4.2,-1.8,.35),(-3,-2.9,.34),(-1.2,-3.2,.34),(.4,-3.6,.34),(2.6,-3.3,.34),(4,-2.2,.34),(4.4,-.4,.5)];sp.points.add(len(pts)-1)
    for p,q in zip(sp.points,pts):p.co=(*q,1)
    sp.use_endpoint_u=True;cu.resolution_u=40;sl=mat('schlauch',(.16,.2,.28),.5);n=sl.node_tree;tc=n.nodes.new('ShaderNodeTexCoord');wv=n.nodes.new('ShaderNodeTexWave');wv.inputs['Scale'].default_value=30;wv.bands_direction='X';bu=n.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=1;bu.inputs['Distance'].default_value=.1;n.links.new(tc.outputs['UV'],wv.inputs['Vector']);n.links.new(wv.outputs[0],bu.inputs['Height']);n.links.new(bu.outputs[0],n.nodes['Principled BSDF'].inputs['Normal']);o=bpy.data.objects.new('h',cu);bpy.context.collection.objects.link(o);o.data.materials.append(sl)
    so=mat('socke',(.72,.70,.64),.95);bump(so,90,.5,dist=.02);o=box((1.5,.62,.3),(3.4,1.9,.2),so,(0,0,.5));sd=o.modifiers.new('s','SUBSURF');sd.levels=3;sd.render_levels=3
    for p,en,co,sz in(((-5,-4,7),900,(1,.82,.6),2.5),((6,3,6),620,(.5,.7,1),3),((0,6,5),380,(1,.9,.8),2)):
        l=bpy.data.lights.new('a','AREA');l.energy=en;l.size=sz;l.color=co;q=bpy.data.objects.new('a',l);bpy.context.collection.objects.link(q);q.location=p;q.rotation_euler=(-V(p)).to_track_quat('-Z','Y').to_euler()
    c=kam(34);c.data.dof.use_dof=True;c.data.dof.aperture_fstop=.35
    def f(t):
        u=sm(E(t,26.2,32.5));pos=VL((-4.2,-11.5,5.8),(3.6,-9.6,3.9),u);zi=VL((-1.2,0,1.3),(1.6,-.5,1.5),u);blick(c,pos,zi);c.data.dof.focus_distance=(zi-pos).length;return {}
    return f,26.2,32.5,3
def H1():
    reset();w=csm(False,True);erde(60,(0,175,-14),(.35,0,2.6));sun((-.85,-.35,.42),4.6);c=kam(30)
    def f(t):
        u=E(t,32.2,34.8);w.location=(1,L(-4,14,u),L(2,-1,u));w.rotation_euler=(t*.15,.1,-1.3);blick(c,(5,-17,6),(0,30,-4));return {}
    return f,32.2,34.8,4
def H2():
    reset();w=csm(False,True);erde(900,(0,500,-1040),(.5,0,2.2),.8);sun((-.9,.5,.25),2.2);li=punkt((0,0,0),9000,(1,.42,.12),1.5);l2=punkt((0,0,0),2500,(1,.6,.25),1);c=kam(34)
    gl=mat('glut',(0,0,0),.9,0,(1,.33,.07),14);sh=zyl(1.9,.12,(-3.74,0,0),gl);sh.parent=w
    def f(t):
        d=V((.8,.0,-.6));w.rotation_euler=(t*.2,.0,0);w.rotation_euler=(-d).to_track_quat('X','Z').to_euler();w.rotation_euler.rotate_axis('X',t*.15);w.location=-(d*-1)*0+V((math.sin(t*23)*.03,0,math.cos(t*27)*.03))+(-d)*1.9
        bpy.context.view_layer.update();h=w.matrix_world@V((-4.6,0,0));li.location=h+V((0,-1,0));l2.location=w.matrix_world@V((-2,-3,1.5));blick(c,(-1.2,-15.5,1.6),(0,0,.4));return {'schild':w.matrix_world@V((-3.9,0,0)),'nase':w.matrix_world@V((1,0,0)),'hinten':w.matrix_world@V((14,0,0))}
    return f,34.7,38.6,4
def I():
    reset(0);himmel(22,-1.1,.26);sun((-.75,-.5,.42),4,.6);me=mat('meer',(.012,.05,.085),.12);n=me.node_tree;tc=n.nodes.new('ShaderNodeTexCoord');a=None
    for sc,de,st in((.02,3,1),(.12,5,.45)):
        q=n.nodes.new('ShaderNodeTexNoise');q.inputs['Scale'].default_value=sc;q.inputs['Detail'].default_value=de;n.links.new(tc.outputs['Object'],q.inputs['Vector']);bu=n.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=st;bu.inputs['Distance'].default_value=6 if sc<.05 else 1.2;n.links.new(q.outputs[0],bu.inputs['Height'])
        if a:n.links.new(a.outputs[0],bu.inputs['Normal'])
        a=bu
    n.links.new(a.outputs[0],n.nodes['Principled BSDF'].inputs['Normal']);bpy.ops.mesh.primitive_plane_add(size=9000,location=(0,0,-150));bpy.context.object.data.materials.append(me)
    w=leer('w');k=csm(False,True);k.rotation_euler=(0,-math.pi/2,0);k.parent=w
    alu=bpy.data.materials['folie'];alu.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.32,.25,.2,1);alu.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.5
    N=72;mats=[mat('or',(.85,.16,.03),.7),mat('we',(.9,.88,.84),.7)];
    for m in mats:m.node_tree.nodes['Principled BSDF'].inputs['Transmission Weight'].default_value=0
    ch=[]
    for i in range(3):
        a=i*2*math.pi/3+.5;ax=V((math.cos(a)*.42,math.sin(a)*.42,1)).normalized();e=leer('ch');e.parent=w;e.rotation_euler=ax.to_track_quat('Z','Y').to_euler();vs=[];fs=[];mi=[];RI=14;R=6.6
        for j in range(RI+1):
            th=.1+j/RI*1.45
            for q in range(N):
                ph=q/N*2*math.pi;rr_=R*math.sin(th)*(1+.045*abs(math.sin(ph*12)) *(j/RI));vs.append((rr_*math.cos(ph),rr_*math.sin(ph),21+R*.72*math.cos(th)))
        for j in range(RI):
            for q in range(N):fs.append((j*N+q,j*N+(q+1)%N,(j+1)*N+(q+1)%N,(j+1)*N+q));mi.append((q//6)%2)
        d=bpy.data.meshes.new('c');d.from_pydata(vs,[],fs);d.shade_smooth();o=bpy.data.objects.new('c',d);bpy.context.collection.objects.link(o);o.parent=e
        for m in mats:d.materials.append(m)
        for p,x in zip(d.polygons,mi):p.material_index=x
        cu=bpy.data.curves.new('l','CURVE');cu.dimensions='3D';cu.bevel_depth=.022
        for q in range(0,24):
            ph=q/24*2*math.pi;s=cu.splines.new('POLY');s.points.add(1);s.points[0].co=(0,0,.3,1);s.points[1].co=(R*math.cos(ph),R*math.sin(ph),21+R*.05,1)
        o=bpy.data.objects.new('l',cu);bpy.context.collection.objects.link(o);o.parent=e;o.data.materials.append(mats[1]);ch.append(e)
    c=kam(31)
    def f(t):
        u=E(t,39.7,44.6);w.location=(0,0,L(16,-4,u));w.rotation_euler=(math.sin(t*.9)*.05,math.cos(t*.7)*.05,t*.06);blick(c,VL((18,-46,-9),(9,-43,-6),u),(0,0,L(24,8,u)));return {'kaps':V(w.location)}
    return f,39.7,44.6,4
def J():
    reset();mond(400,(0,0,-409),(1.1,.3,.5),True);erde(46,(-10,420,74),(.45,0,1.7));sun((-.9,.0,.35),4.4);c=kam(30)
    def f(t):
        u=E(t,44.3,50.4);blick(c,(0,L(-40,-22,u),L(4,13,u)),(0,60,L(6,16,u)));return {}
    return f,44.3,50.4,2
if __name__=='__main__':
    mode=sys.argv[1]
    for nm in sys.argv[2].split(','):
        t0=time.time();f,a,b,fps=globals()[nm]();s=bpy.context.scene;out=f'/home/claude/v3d/r/{nm}';os.makedirs(out,exist_ok=True)
        ts=[a+i/fps for i in range(int((b-a)*fps)+2)] if mode=='film' else [a+(b-a)*float(x) for x in sys.argv[3].split(',')]
        an={}
        for i,t in enumerate(ts):
            r=f(t);bpy.context.view_layer.update();an[i]={'t':t,**{k:[*wcv(s,s.camera,v)][:2] for k,v in r.items()}}
            still(f'{out}/{"f" if mode=="film" else "s"}{i:03d}.jpg')
        if mode=='film':json.dump(an,open(out+'/an.json','w'))
        print('FERTIG',nm,len(ts),round(time.time()-t0,1),flush=True)

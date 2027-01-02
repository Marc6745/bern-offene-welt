import sys,json,time,os;sys.path.insert(0,'/home/claude/v3d')
from szene import *
import numpy as np,cv2
from scipy.interpolate import PchipInterpolator
from bpy_extras.object_utils import world_to_camera_view as wcv
VD='/home/claude/v-hudson/'
JT=json.load(open(VD+'time_v.json'));FI={};TG={}
for l in JT['lines']:
    FI.setdefault(l['sc'],l['t'])
    for w in l['words']:
        if w.get('tag'):TG[l['sc']+w['tag']]=w['t']
E=lambda t,a,b:max(0,min(1,(t-a)/(b-a)));sm=lambda x:x*x*(3-2*x);L=lambda a,b,u:a+(b-a)*u;VL=lambda a,b,u:V(a).lerp(V(b),u)
DUNST=(.95,.82,.70)
def himmel(hoehe=12,az=38,st=.15):
    w=bpy.context.scene.world.node_tree;w.nodes.clear();o=w.nodes.new('ShaderNodeOutputWorld');b=w.nodes.new('ShaderNodeBackground');s=w.nodes.new('ShaderNodeTexSky')
    for k,v in(('sun_elevation',math.radians(hoehe)),('sun_rotation',math.radians(az)),('sun_disc',False),('dust_density',1.6),('aerosol_density',1.4)):
        try:setattr(s,k,v)
        except Exception:pass
    # Wolken
    tc=w.nodes.new('ShaderNodeTexCoord');mp=w.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,1,4.5);no=w.nodes.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=2.6;no.inputs['Detail'].default_value=7;no.inputs['Roughness'].default_value=.58;r=w.nodes.new('ShaderNodeMapRange');r.inputs[1].default_value=.5;r.inputs[2].default_value=.72;r.inputs[4].default_value=.75;mx=w.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[7].default_value=(4.6,4.3,4.1,1)
    K=w.links.new;K(tc.outputs['Generated'],mp.inputs[0]);K(mp.outputs[0],no.inputs['Vector']);K(no.outputs[0],r.inputs[0]);K(r.outputs[0],mx.inputs[0]);K(s.outputs[0],mx.inputs[6]);K(mx.outputs[2],b.inputs[0]);b.inputs[1].default_value=st;K(b.outputs[0],o.inputs[0])
    a=math.radians(az);e=math.radians(hoehe);d=(math.sin(a)*math.cos(e),math.cos(a)*math.cos(e),math.sin(e));sun(d,5.6,.5,(1,.76,.52));return d
def dunst(m,weit=9500,farbe=DUNST,st=.50):
    n=m.node_tree;out=[x for x in n.nodes if x.type=='OUTPUT_MATERIAL'][0];alt=out.inputs[0].links[0].from_socket;cd=n.nodes.new('ShaderNodeCameraData');d=n.nodes.new('ShaderNodeMath');d.operation='DIVIDE';d.inputs[1].default_value=-weit;ex=n.nodes.new('ShaderNodeMath');ex.operation='EXPONENT';su=n.nodes.new('ShaderNodeMath');su.operation='SUBTRACT';su.inputs[0].default_value=1;em=n.nodes.new('ShaderNodeEmission');em.inputs[0].default_value=(*farbe,1);em.inputs[1].default_value=st;mi=n.nodes.new('ShaderNodeMixShader');K=n.links.new;K(cd.outputs['View Distance'],d.inputs[0]);K(d.outputs[0],ex.inputs[0]);K(ex.outputs[0],su.inputs[1]);K(su.outputs[0],mi.inputs[0]);K(alt,mi.inputs[1]);K(em.outputs[0],mi.inputs[2]);K(mi.outputs[0],out.inputs[0])
def mesh(name,vs,fs,m,smooth=False,uv=None):
    d=bpy.data.meshes.new(name);d.from_pydata(vs,[],fs)
    if uv is not None:
        l=d.uv_layers.new(name='UV');l.data.foreach_set('uv',np.asarray(uv,dtype=np.float32).ravel())
    if smooth:d.shade_smooth()
    o=bpy.data.objects.new(name,d);bpy.context.collection.objects.link(o)
    if m:d.materials.append(m)
    return o
def rumpftex():
    f='/home/claude/v3d/rumpf.png'
    H_,W_=2048,8192;im=np.full((H_,W_,3),(236,238,240),np.uint8);X=lambda x:int((x+18.8)/37.6*W_)
    for s in(1,-1):
        A=lambda deg:int(((deg if s>0 else 360-deg)%360)/360*H_)
        # Bauch grau, blauer Streifen
        y0,y1=sorted((A(108),A(180)));cv2.rectangle(im,(0,y0),(W_,y1),(170,166,160),-1)
        for a0,a1,c in((99,104,(120,52,22)),(104,106,(60,60,200))):
            y0,y1=sorted((A(a0),A(a1)));cv2.rectangle(im,(0,y0),(X(15.5),y1),c,-1)
        for i in range(52):
            x=12.6-i*.5
            if abs(x-11.9)<.2 or -1.5<x<-.9:pass
            cx,cy=X(x),A(77);cv2.ellipse(im,(cx,cy),(26,22),0,0,360,(200,203,206),-1,16);cv2.ellipse(im,(cx,cy),(18,16),0,0,360,(38,32,28),-1,16)
        for x in(13.9,-13.0):
            y0,y1=sorted((A(62),A(99)));cv2.rectangle(im,(X(x)-90,y0),(X(x)+90,y1),(150,152,155),5);cv2.ellipse(im,(X(x),A(74)),(14,13),0,0,360,(38,32,28),-1)
        for x in(1.4,.4):
            y0,y1=sorted((A(66),A(88)));cv2.rectangle(im,(X(x)-52,y0),(X(x)+52,y1),(150,152,155),4)
        # Cockpitfenster
        for x0,x1,a0,a1 in((16.95,17.45,6,37),(16.35,17.0,41,63),(15.75,16.3,48,66)):
            p=np.array([(X(x0),A(a0)),(X(x1),A(a0+2)),(X(x1),A(a1)),(X(x0),A(a1+1))]);cv2.fillPoly(im,[p],(26,22,20),16);cv2.polylines(im,[p],True,(120,122,125),7,16)
    for x in np.arange(-16,16,2.65):cv2.line(im,(X(x),0),(X(x),H_),(212,214,217),3)
    rng=np.random.default_rng(1);sch=cv2.resize(rng.random((16,128)),(W_,H_),interpolation=cv2.INTER_CUBIC);im=np.clip(im*(.95+.07*sch[...,None]),0,255).astype(np.uint8);cv2.imwrite(f,im);return f
def profil(n=18):
    x=(1-np.cos(np.linspace(0,np.pi,n)))/2;y=.6*(.2969*np.sqrt(x)-.126*x-.3516*x**2+.2843*x**3-.1036*x**4);return [(a,b) for a,b in zip(x,y)]+[(a,-b*.75) for a,b in zip(x[-2:0:-1],y[-2:0:-1])]
def fluegel(secs,m,achse='y',name='fl'):
    P_=profil();k=len(P_);vs=[];fs=[]
    for(s,xl,xt,z,d) in secs:
        for a,b in P_:
            x=xl+(xt-xl)*a;h=b*(xl-xt)*d
            vs.append((x,s,z+h) if achse=='y' else (x,h,s))
    for j in range(len(secs)-1):
        for i in range(k):fs.append((j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i))
    fs.append(tuple(range(k)));fs.append(tuple(range((len(secs)-1)*k,len(secs)*k)));return mesh(name,vs,fs,m,True)
def flieger(people=False):
    w=leer('jet');alt=set(bpy.data.objects);S_=[(18.8,.04,-.5),(18.6,.34,-.48),(18.2,.66,-.42),(17.5,1.03,-.3),(16.6,1.38,-.17),(15.4,1.70,-.07),(14.0,1.91,-.02),(12.5,1.98,0),(0,1.98,0),(-7,1.98,0),(-10,1.84,.13),(-13,1.44,.46),(-16,.86,.84),(-18.3,.34,1.12),(-18.8,.1,1.16)][::-1]
    xs=[a[0] for a in S_];fr=PchipInterpolator(xs,[a[1] for a in S_]);fz=PchipInterpolator(xs,[a[2] for a in S_]);X=np.concatenate([np.linspace(-18.8,12.5,60),np.linspace(12.7,18.8,34)]);N=72;vs=[];fs=[];uv=[]
    for x in X:
        for i in range(N+1):
            a=i/N*2*math.pi;r=float(fr(x));vs.append((x,math.sin(a)*r,float(fz(x))+math.cos(a)*r))
    for j in range(len(X)-1):
        for i in range(N):
            fs.append((j*(N+1)+i,(j+1)*(N+1)+i,(j+1)*(N+1)+i+1,j*(N+1)+i+1));u0,u1=(X[j]+18.8)/37.6,(X[j+1]+18.8)/37.6
            for u,v in((u0,i),(u1,i),(u1,i+1),(u0,i+1)):uv.append((u,1-v/N))
    lack=mat('lack',(1,1,1),.22);n=lack.node_tree;t=bild(n,rumpftex() if not os.path.exists('/home/claude/v3d/rumpf.png') else '/home/claude/v3d/rumpf.png');n.links.new(t.outputs[0],n.nodes['Principled BSDF'].inputs['Base Color']);n.nodes['Principled BSDF'].inputs['Coat Weight'].default_value=.4
    mesh('rumpf',vs,fs,lack,True,uv)
    grau=mat('grau',(.56,.58,.60),.32,.25);weiss=mat('ws',(.84,.85,.86),.25);blau=mat('bl',(.03,.10,.34),.25);blau.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value=.4;metall=mat('mt',(.75,.76,.78),.16,1);dk=mat('dk',(.015,.015,.018),.6);heiss=mat('hs',(.22,.19,.17),.35,.9)
    for s in(1,-1):
        fluegel([(s*.5,5.2,-2.4,-1.2,1.25),(s*1.9,4.6,-2.3,-1.1,1.2),(s*6.3,1.9,-2.3,-.72,1.0),(s*12,-1.6,-4.1,-.2,.9),(s*16.9,-4.5,-6.0,.28,.85)],grau)
        fluegel([(s*16.9,-4.6,-6.0,.28,.8),(s*17.0,-5.2,-6.3,1.1,.5)],blau)
        fluegel([(s*.3,-13.8,-17.6,1.0,.8),(s*6.2,-16.9,-18.7,1.5,.7)],weiss)
        # Triebwerk
        for pr,m_ in(([(5.0,1.0),(5.12,1.08),(5.0,1.16)],metall),([(5.0,1.16),(4.3,1.24),(3.2,1.24),(1.9,1.1),(1.2,.95)],weiss),([(5.0,1.0),(4.4,.93),(4.1,.9)],metall),([(1.6,.72),(.6,.55),(.1,.42)],heiss),([(1.3,.9),(1.3,.6)],dk)):
            v=[];f=[];M=64
            for a,r in pr:
                for i in range(M):v.append((a,s*5.75+r*math.cos(i/M*2*math.pi),-2.25+r*math.sin(i/M*2*math.pi)))
            for j in range(len(pr)-1):
                for i in range(M):f.append((j*M+i,j*M+(i+1)%M,(j+1)*M+(i+1)%M,(j+1)*M+i))
            mesh('tw',v,f,m_,True)
        zyl(.92,.05,(4.05,s*5.75,-2.25),dk)
        for i in range(22):
            a=i/22*2*math.pi;o=box((.05,.17,.62),(4.15,s*5.75+math.sin(a)*.55,-2.25+math.cos(a)*.55),heiss);o.rotation_euler=(-a,.5,0)
        zyl(.24,.5,(4.25,s*5.75,-2.25),metall,r2=.02)
        o=box((3.6,.28,1.0),(1.9,s*5.75,-1.15),weiss)
    fluegel([(1.4,-11.4,-17.5,0,.75),(2.6,-12.9,-17.7,0,.7),(7.4,-16.4,-18.7,0,.6)],blau,'z')
    for o in set(bpy.data.objects)-alt:
        if o.parent is None:o.parent=w
    for m in(lack,grau,weiss,blau):dunst(m,14000)
    return w
def stadt(ost=True,dicht=1):
    rg=np.random.default_rng(4);vs=[];fs=[]
    def q(x,y,bx,by,h,z=0):
        i=len(vs);a,b=bx/2,by/2;vs.extend([(x-a,y-b,z),(x+a,y-b,z),(x+a,y+b,z),(x-a,y+b,z),(x-a,y-b,h),(x+a,y-b,h),(x+a,y+b,h),(x-a,y+b,h)]);fs.extend([(i,i+1,i+5,i+4),(i+1,i+2,i+6,i+5),(i+2,i+3,i+7,i+6),(i+3,i,i+4,i+7),(i+4,i+5,i+6,i+7)])
    for yi in range(-75,110):
        for xi in range(34):
            x=-(690+xi*78+rg.uniform(-4,4));y=yi*72+rg.uniform(-4,4)
            if xi>=12 and xi<22 and -48<yi<-2:continue   # Park
            tief=1-abs(xi-12)/30;mid=math.exp(-((y-2300)/1100)**2);dt=math.exp(-((y-7000)/700)**2)
            h=rg.gamma(2.2,11)+14+mid*tief*rg.gamma(1.6,62)+dt*rg.gamma(1.8,80);h=min(h,330);b=rg.uniform(44,64);c=rg.uniform(40,60)
            if h>95:
                q(x,y,b,c,h*.45);q(x,y,b*.72,c*.72,h*.85,h*.45);q(x,y,b*.45,c*.45,h,h*.85)
                if h>210:q(x,y,2.5,2.5,h*1.18,h)
            else:
                q(x,y,b,c,h)
                if rg.random()<.6:q(x+rg.uniform(-10,10),y+rg.uniform(-10,10),9,8,h+rg.uniform(3,7),h)
    for yi in range(-60,90):
        for xi in range(20):
            x=700+xi*95+rg.uniform(-18,18);y=yi*85+rg.uniform(-18,18);h=rg.gamma(2,5)+8+(rg.random()<.03)*rg.uniform(40,110);z=min(45,max(0,(x-760)*.3));q(x,y,rg.uniform(20,55),rg.uniform(20,50),z+h,z-5)
    for i in range(46):  # Piers
        y=-900+i*130+rg.uniform(-20,20);q(-575-rg.uniform(0,20),y,180,rg.uniform(18,34),4,-1)
        if rg.random()<.5:q(-590,y,120,16,11,4)
    m=mat('haus',(.5,.45,.4),.75);n=m.node_tree;b=n.nodes['Principled BSDF'];K=n.links.new;g=n.nodes.new('ShaderNodeNewGeometry');sp=n.nodes.new('ShaderNodeSeparateXYZ');K(g.outputs['Position'],sp.inputs[0]);sn=n.nodes.new('ShaderNodeSeparateXYZ');K(g.outputs['True Normal'],sn.inputs[0])
    def M(op,a,c=None,d=None):
        x=n.nodes.new('ShaderNodeMath');x.operation=op
        for i,v in enumerate((a,c,d)):
            if v is None:continue
            if isinstance(v,(int,float)):x.inputs[i].default_value=v
            else:K(v,x.inputs[i])
        return x.outputs[0]
    ax=M('ABSOLUTE',sn.outputs[0]);u=M('ADD',M('MULTIPLY',sp.outputs[1],ax),M('MULTIPLY',sp.outputs[0],M('SUBTRACT',1,ax)))
    fu=M('FRACT',M('DIVIDE',u,3.4));fz=M('FRACT',M('DIVIDE',sp.outputs[2],3.8));win=M('MULTIPLY',M('MULTIPLY',M('GREATER_THAN',fu,.28),M('LESS_THAN',fu,.82)),M('MULTIPLY',M('GREATER_THAN',fz,.3),M('LESS_THAN',fz,.86)))
    wand=M('LESS_THAN',sn.outputs[2],.5);cd=n.nodes.new('ShaderNodeCameraData');nah=n.nodes.new('ShaderNodeMapRange');nah.inputs[1].default_value=500;nah.inputs[2].default_value=2200;nah.inputs[3].default_value=1;nah.inputs[4].default_value=.0;K(cd.outputs['View Distance'],nah.inputs[0])
    wi=M('MULTIPLY',M('ADD',M('MULTIPLY',win,nah.outputs[0]),M('MULTIPLY',M('SUBTRACT',1,nah.outputs[0]),.4)),wand)
    cr=n.nodes.new('ShaderNodeValToRGB');e=cr.color_ramp.elements;cr.color_ramp.interpolation='CONSTANT';cols=[(.33,.2,.14),(.52,.43,.33),(.24,.25,.28),(.6,.56,.49),(.4,.28,.2),(.18,.22,.28),(.55,.5,.45),(.3,.3,.31)];e[0].color=(*cols[0],1);e[1].position=.125;e[1].color=(*cols[1],1)
    for i in range(2,8):x=e.new(i/8);x.color=(*cols[i],1)
    K(g.outputs['Random Per Island'],cr.inputs[0]);mx=n.nodes.new('ShaderNodeMix');mx.data_type='RGBA';K(wi,mx.inputs[0]);K(cr.outputs[0],mx.inputs[6]);mx.inputs[7].default_value=(.035,.05,.07,1);ro=n.nodes.new('ShaderNodeMix');ro.data_type='RGBA';K(wand,ro.inputs[0]);ro.inputs[6].default_value=(.2,.19,.185,1);K(mx.outputs[2],ro.inputs[7]);K(ro.outputs[2],b.inputs['Base Color']);K(M('SUBTRACT',.8,M('MULTIPLY',wi,.66)),b.inputs['Roughness'])
    cb=n.nodes.new('ShaderNodeCombineXYZ');K(M('FLOOR',M('DIVIDE',u,3.4)),cb.inputs[0]);K(M('FLOOR',M('DIVIDE',sp.outputs[2],3.8)),cb.inputs[1]);K(M('MULTIPLY',g.outputs['Random Per Island'],97),cb.inputs[2]);wn=n.nodes.new('ShaderNodeTexWhiteNoise');K(cb.outputs[0],wn.inputs['Vector']);an_=M('MULTIPLY',M('MULTIPLY',M('GREATER_THAN',wn.outputs['Value'],.93),win),M('MULTIPLY',nah.outputs[0],wand));b.inputs['Emission Color'].default_value=(1,.66,.32,1);K(M('MULTIPLY',an_,1.5),b.inputs['Emission Strength'])
    rn=n.nodes.new('ShaderNodeTexNoise');rn.inputs['Scale'].default_value=.06;K(g.outputs['Position'],rn.inputs['Vector']);rr_=n.nodes.new('ShaderNodeValToRGB');rr_.color_ramp.elements[0].color=(.06,.058,.055,1);rr_.color_ramp.elements[1].color=(.36,.33,.3,1);rr_.color_ramp.elements[0].position=.3;rr_.color_ramp.elements[1].position=.7;K(rn.outputs[0],rr_.inputs[0]);K(rr_.outputs[0],ro.inputs[6]);dunst(m)
    mesh('stadt',vs,fs,m)
    tv=[];tf=[];ico=[(0,0,1),(.89,0,.45),(.28,.85,.45),(-.72,.53,.45),(-.72,-.53,.45),(.28,-.85,.45),(.72,.53,-.45),(-.28,.85,-.45),(-.89,0,-.45),(-.28,-.85,-.45),(.72,-.53,-.45),(0,0,-1)];ifc=[(0,1,2),(0,2,3),(0,3,4),(0,4,5),(0,5,1),(1,6,2),(2,7,3),(3,8,4),(4,9,5),(5,10,1),(6,7,2),(7,8,3),(8,9,4),(9,10,5),(10,6,1)]
    for k in range(5200):
        if k<4200:x=-690-rg.uniform(11.6,21.6)*78;y=rg.uniform(-48,-2)*72
        else:x=rg.uniform(650,780) if k%2 else -rg.uniform(622,655);y=rg.uniform(-5000,6000)
        i=len(tv);R=rg.uniform(3.5,7.5);z0=(0 if x<0 else max(0,(x-650)*.25))+R*.9;tv+= [(x+a*R*rg.uniform(.8,1.2),y+b_*R*rg.uniform(.8,1.2),z0+c*R*rg.uniform(.8,1.2)) for a,b_,c in ico];tf+=[tuple(i+q_ for q_ in f_) for f_ in ifc]
    bm=mat('baum',(.10,.085,.05),.95);bn=bm.node_tree;gg=bn.nodes.new('ShaderNodeNewGeometry');cc=bn.nodes.new('ShaderNodeValToRGB');cc.color_ramp.elements[0].color=(.07,.055,.035,1);cc.color_ramp.elements[1].color=(.17,.15,.07,1);bn.links.new(gg.outputs['Random Per Island'],cc.inputs[0]);bn.links.new(cc.outputs[0],bn.nodes['Principled BSDF'].inputs['Base Color']);dunst(bm);mesh('baeume',tv,tf,bm)
    gr=mat('boden',(.13,.125,.11),.95);no=gr.node_tree.nodes.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=.02;no.inputs['Detail'].default_value=6;rp=gr.node_tree.nodes.new('ShaderNodeValToRGB');rp.color_ramp.elements[0].color=(.07,.07,.06,1);rp.color_ramp.elements[1].color=(.24,.21,.16,1);tc=gr.node_tree.nodes.new('ShaderNodeTexCoord');gr.node_tree.links.new(tc.outputs['Object'],no.inputs['Vector']);gr.node_tree.links.new(no.outputs[0],rp.inputs[0]);gr.node_tree.links.new(rp.outputs[0],gr.node_tree.nodes['Principled BSDF'].inputs['Base Color']);dunst(gr)
    B=150000;mesh('land',[(-B,-B,1.5),(-620,-B,1.5),(-620,B,1.5),(-B,B,1.5),(620,-B,1.5),(700,-B,8),(700,B,8),(620,B,1.5),(B,-B,48),(B,B,48),(820,-B,40),(820,B,40)],[(0,1,2,3),(4,5,6,7),(5,10,11,6),(10,8,9,11)],gr)
def fluss():
    me=mat('meer',(.018,.045,.055),.1);n=me.node_tree;tc=n.nodes.new('ShaderNodeTexCoord');a=None
    for sc,de,st,di in((.012,3,.55,7),(.09,4,.4,1.1),(.7,3,.25,.14)):
        q=n.nodes.new('ShaderNodeTexNoise');q.inputs['Scale'].default_value=sc;q.inputs['Detail'].default_value=de;n.links.new(tc.outputs['Object'],q.inputs['Vector']);bu=n.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=st;bu.inputs['Distance'].default_value=di;n.links.new(q.outputs[0],bu.inputs['Height'])
        if a:n.links.new(a.outputs[0],bu.inputs['Normal'])
        a=bu
    n.links.new(a.outputs[0],n.nodes['Principled BSDF'].inputs['Normal']);dunst(me);B=150000;mesh('fluss',[(-640,-B,0),(640,-B,0),(640,B,0),(-640,B,0)],[(0,1,2,3)],me)
def bruecke(y):
    st=mat('stahl',(.36,.39,.42),.5,.5);dunst(st);vs=[];fs=[]
    def balken(a,b,d):
        a,b=V(a),V(b);r=(b-a).normalized();s=r.cross(V((0,1,0)) if abs(r.y)<.9 else V((1,0,0))).normalized()*d/2;t=r.cross(s).normalized()*d/2;i=len(vs)
        for p in(a,b):
            for q in(s+t,s-t,-s-t,-s+t):vs.append(tuple(p+q))
        for k in range(4):fs.append((i+k,i+(k+1)%4,i+4+(k+1)%4,i+4+k))
    for X in(-430,430):
        for sy in(-16,16):
            for dx in(-9,9):balken((X+dx,y+sy-3,0),(X+dx,y+sy-3,184),3.2);balken((X+dx,y+sy+3,0),(X+dx,y+sy+3,184),3.2)
            for k in range(12):
                z0,z1=k*15.3,(k+1)*15.3
                balken((X-9,y+sy,z0),(X+9,y+sy,z1),1.3);balken((X+9,y+sy,z0),(X-9,y+sy,z1),1.3);balken((X-9,y+sy,z1),(X+9,y+sy,z1),1.5)
        for k in(5,8,11,12):balken((X,y-16,k*15.3),(X,y+16,k*15.3),5)
        for k in range(12):
            if k in(4,5):continue
            for dx in(-9,9):balken((X+dx,y-16,k*15.3),(X+dx,y+16,(k+1)*15.3),1.2);balken((X+dx,y+16,k*15.3),(X+dx,y-16,(k+1)*15.3),1.2)
    for z in(66,75):
        i=len(vs);vs.extend([(-780,y-17,z),(780,y-17,z),(780,y+17,z),(-780,y+17,z),(-780,y-17,z+1.5),(780,y-17,z+1.5),(780,y+17,z+1.5),(-780,y+17,z+1.5)]);fs.extend([(i,i+1,i+2,i+3),(i+4,i+5,i+6,i+7),(i,i+1,i+5,i+4),(i+3,i+2,i+6,i+7)])
    for k in range(104):
        x=-780+k*15
        for s in(-17,17):balken((x,y+s,67),(x+7.5,y+s,75),.9);balken((x+7.5,y+s,75),(x+15,y+s,67),.9)
    f=lambda x:184-(1-(x/430)**2)*100 if abs(x)<=430 else 184-(abs(x)-430)/350*108
    for s in(-16,16):
        xs=np.linspace(-780,780,79)
        for a,b in zip(xs,xs[1:]):balken((a,y+s,f(a)),(b,y+s,f(b)),2.0)
        for x in np.arange(-765,780,18):
            if f(x)>79:balken((x,y+s,76),(x,y+s,f(x)),.35)
    mesh('bruecke',vs,fs,st)
    cs=[mat('a%d'%i,c,.3) for i,c in enumerate(((.6,.6,.62),(.05,.05,.06),(.5,.04,.03),(.7,.55,.05),(.1,.15,.3)))];rg=random.Random(2)
    for i in range(90):box((4.4,1.9,1.5),(rg.uniform(-760,760),y+rg.choice([-12,-8,-4,4,8,12]),77.3),rg.choice(cs))
def faehre(p,rot,s=1):
    w=leer('f');ws=mat('fw',(.85,.86,.87),.35);bl=mat('fb',(.03,.12,.36),.35);gl=mat('fg',(.02,.03,.04),.1);rt=mat('fr',(.6,.05,.03),.5);al=[]
    v=[];f=[];P=[(-13,0),(-13,4),(6,4.1),(11,2.6),(14,0),(11,-2.6),(6,-4.1),(-13,-4)]
    for z,k in((-.6,.86),(2.2,1)):
        for x,y in P:v.append((x*(k if x>0 else 1),y*k,z))
    for i in range(8):f.append((i,(i+1)%8,8+(i+1)%8,8+i))
    f.append(tuple(range(8,16)));al.append(mesh('h',v,f,bl));al+=[box((19,7.2,2.3),(-2.6,0,3.35),ws),box((18.4,7.3,1.0),(-2.5,0,3.6),gl),box((12,6.4,.2),(-4,0,4.6),ws),box((4.6,5,2.1),(3.2,0,5.5),ws),box((4.7,5.1,.9),(3.3,0,5.8),gl),box((.2,.2,3),(1,0,7.8),ws),box((13,.1,.9),(-6,3.1,5.1),ws),box((13,.1,.9),(-6,-3.1,5.1),ws),box((2.2,2.2,.5),(12.1,0,2.5),ws)]
    al+=leute([(-10+i*1.0,(-1)**i*1.6,4.7) for i in range(11)])
    for o in al:o.parent=w
    w.location=p;w.rotation_euler=(0,0,rot);w.scale=(s,)*3;return w
LM=[]
def leute(ps):
    global LM
    if not any(m.name.startswith('p0') for m in bpy.data.materials):LM=[mat('p%d'%i,c,.8) for i,c in enumerate(((.02,.025,.04),(.35,.05,.04),(.05,.08,.2),(.25,.2,.14),(.8,.55,.03),(.03,.03,.03)))]+[mat('haut',(.55,.36,.26),.6),mat('haar',(.05,.03,.02),.8)]
    rg=random.Random(len(ps));o_=[]
    for p in ps:
        h=rg.uniform(.93,1.06);m=rg.choice(LM[:6]);a=rg.uniform(0,6.3);e=leer('m');e.location=p;e.rotation_euler=(0,0,a);e.scale=(h,)*3
        for s in(-1,1):
            bpy.ops.mesh.primitive_cylinder_add(radius=.085,depth=.85,location=(0,s*.1,.42),vertices=10);o=bpy.context.object;o.data.materials.append(LM[5]);o.parent=e
            bpy.ops.mesh.primitive_cylinder_add(radius=.06,depth=.62,location=(.04,s*.27,1.12),vertices=8,rotation=(s*.12,-.1,0));o=bpy.context.object;o.data.materials.append(m);o.parent=e
        bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=14,ring_count=10,location=(0,0,1.12));o=bpy.context.object;o.scale=(.17,.24,.36);o.data.materials.append(m);o.parent=e;bpy.ops.object.shade_smooth()
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.115,segments=14,ring_count=10,location=(.01,0,1.6));o=bpy.context.object;o.data.materials.append(LM[6]);o.parent=e;bpy.ops.object.shade_smooth()
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.122,segments=14,ring_count=10,location=(-.02,0,1.64));o=bpy.context.object;o.data.materials.append(LM[7]);o.parent=e;bpy.ops.object.shade_smooth()
        o_.append(e)
    return o_
def gans():
    w=leer('gans');br=mat('br',(.16,.11,.075),.85);hl=mat('hl',(.5,.45,.38),.85);sw=mat('sw',(.012,.012,.012),.7);wz=mat('wz',(.8,.78,.74),.8)
    for r,s,p,m,ro in((1,(.42,.15,.15),(0,0,0),br,0),(1,(.36,.13,.12),(.02,0,-.045),hl,0),(1,(.2,.09,.05),(-.46,0,.02),sw,0),(1,(.27,.05,.05),(.5,0,.06),sw,-.16),(1,(.075,.055,.055),(.77,0,.11),sw,0),(1,(.04,.06,.035),(.75,0,.085),wz,0),(1,(.06,.022,.018),(.86,0,.1),sw,0)):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=24,ring_count=14,location=p,rotation=(0,ro,0));o=bpy.context.object;o.scale=s;o.data.materials.append(m);o.parent=w;bpy.ops.object.shade_smooth()
    fl=[]
    for s in(1,-1):
        e=leer('fl');e.parent=w;e.location=(.06,s*.09,.05);a=fluegel([(0,.2,-.16,0,.5),(s*.4,.22,-.17,.03,.35)],br);a.parent=e;e2=leer('fs');e2.parent=e;e2.location=(0,s*.4,.03);b=fluegel([(0,.22,-.17,0,.35),(s*.3,.14,-.16,0,.25),(s*.52,-.04,-.16,0,.2)],br);b.parent=e2;fl.append((s,e,e2))
    def schlag(ph):
        for s,e,e2 in fl:e.rotation_euler=(s*(.15+.62*math.sin(ph)),0,0);e2.rotation_euler=(s*(-.15+.5*math.sin(ph-.9)),0,0)
    return w,schlag
def setz(j,p,nick=0,roll=0,kurs=0):
    from mathutils import Matrix
    j.matrix_world=Matrix.Translation(V(p))@Matrix.Rotation(math.pi/2+kurs,4,'Z')@Matrix.Rotation(-nick,4,'Y')@Matrix.Rotation(roll,4,'X')
def an(j,**k):
    bpy.context.view_layer.update();return {a:j.matrix_world@V(p) for a,p in k.items()}
TWP=dict(tl=(.2,5.75,-2.25),tr=(.2,-5.75,-2.25),hl=(-60,5.75,1),hr=(-60,-5.75,1))
def welt(br=None):
    s=reset(0);himmel();stadt();fluss()
    if br is not None:bruecke(br)
    return s
Z=dict(hook=(0,FI['start']-.25),start=(FI['start']-.25,FI['vogel']-.25),gans=(FI['vogel']-.25,TG['vogeleng']+.45),tw=(TG['vogeleng']+.45,FI['stadt']-.2),stadt=(FI['stadt']-.2,FI['wahl']-.2),wahl=(FI['wahl']-.2,FI['fluss']-.2),fluss=(FI['fluss']-.2,FI['bruecke']-.2),br1=(FI['bruecke']-.2,TG['brueckebrace']-1.5),br2=(TG['brueckebrace']-1.5,FI['quiet']),platsch=(FI['quiet']+1.1,FI['rettung']-.2),rett=(FI['rettung']-.2,FI['frage']-.2),ende=(FI['frage']-.2,JT['end']+3.3))
def s_hook():
    welt();j=flieger();c=kam(34);a,b=Z['hook']
    def f(t):
        y=900+62*t;h=120-5*t;setz(j,(-60,y,h),-.03,.03*math.sin(t*1.3));u=sm(E(t,a,b));blick(c,V((-60,y,h))+VL((15,46,-4),(29,33,2.5),u),V((-60,y,h))+V((1,6,1.5)),.03);return an(j,**TWP)
    return f,a,b,4
def s_start():
    welt();j=flieger();c=kam(30);a,b=Z['start']
    def f(t):
        u=E(t,a,b);y=-500+78*(t-a);h=430+9*(t-a);setz(j,(-950,y,h),.13,-.02);blick(c,V((-950,y,h))+VL((46,-20,13),(38,26,8),sm(u)),V((-950,y,h))+V((0,1,2)),-.02);return an(j,**TWP)
    return f,a,b,4
def s_gans():
    welt();j=flieger();c=kam(38);a,b=Z['gans'];rg=random.Random(8);G=[]
    for i in range(13):
        w,s=gans();k=(i+1)//2*(1 if i%2 else -1);G.append((w,s,V((k*1.55+rg.uniform(-.25,.25),-abs(k)*1.25+rg.uniform(-.4,.4),rg.uniform(-.35,.35)+ (0 if i else .1))),rg.random()*6))
    def f(t):
        u=E(t,a,b);P=V((-700,0,850));
        for w,s,o,ph in G:w.location=P+o+V((0,0,.06*math.sin(t*9+ph)));w.rotation_euler=(0,-.04,math.pi/2+.5);s(t*15+ph)
        d=L(520,9,u**1.15);setz(j,P+V((-1.5,-d,-1.5+2.5*(1-u))),.07,0);blick(c,P+VL((3.2,9.6,1.1),(1.8,8.6,.2),sm(u)),P+V((0,-3,.0)),.04);c.data.dof.use_dof=False;return an(j,**TWP)
    return f,a,b,8
def s_tw():
    welt();j=flieger();c=kam(36);a,b=Z['tw'];li=punkt((0,0,0),0,(1,.5,.2),.5)
    def f(t):
        v=t-a;P=V((-700,300+70*v,850));setz(j,P,.05-.03*v,.03*math.sin(t*5));bpy.context.view_layer.update();e=j.matrix_world@V((3.5,-5.75,-2.25));li.location=j.matrix_world@V((-.6,-5.75,-2.2));li.data.energy=5000*math.exp(-v*1.5)*(.7+.3*math.sin(t*50));blick(c,e+VL((9.5,9,1.6),(12,5,2.6),sm(E(t,a,b))),e+V((-2.2,-3.5,.9)),.05);r=an(j,**TWP);r['ein']=j.matrix_world@V((5,-5.75,-2.25));return r
    return f,a,b,5
def s_stadt():
    welt();j=flieger();c=kam(28);a,b=Z['stadt']
    def f(t):
        u=E(t,a,b);P=V((-1150+8*(t-a),1300+72*(t-a),760-18*(t-a)));setz(j,P,-.07,.06);blick(c,P+VL((-16,-40,44),(6,-36,36),sm(u)),P+V((6,22,-16)),.04);return an(j,**TWP)
    return f,a,b,4
def s_wahl():
    welt();j=flieger();c=kam(34);a,b=Z['wahl']
    def f(t):
        u=sm(E(t,a,b));P=V((-500+6*(t-a),-1900+70*(t-a),620-14*(t-a)));r=L(.28,-.10,u);setz(j,P,-.05,r,L(.22,0,u));blick(c,P+VL((-8,35,3.0),(7,33,5.0),u),P+V((0,6,.6)),L(-.05,.03,u));return an(j,**TWP)
    return f,a,b,4
def s_fluss():
    welt();j=flieger();c=kam(28);a,b=Z['fluss']
    def f(t):
        u=E(t,a,b);P=V((20,-2600+70*(t-a),430-16*(t-a)));setz(j,P,-.05,.03*math.sin(t*1.1));blick(c,P+VL((5,-52,19),(-3,-40,12),sm(u)),P+V((0,40,-9)),0);return an(j,**TWP)
    return f,a,b,4
YB=0
def s_br1():
    welt(YB);j=flieger();c=kam(23);a,b=Z['br1']
    def f(t):
        u=E(t,a,b);y=-270+(t-a)*105;setz(j,(-345,y,238-(t-a)*6),-.04,.03);blick(c,V((-318,YB+150+14*u,L(70,80,u))),VL((-372,YB-20,158),(-352,YB+10,196),sm(u)),.04);return an(j,**TWP)
    return f,a,b,6
def s_br2():
    welt(YB);j=flieger();c=kam(28);a,b=Z['br2']
    def f(t):
        v=t-a;u=E(t,a,b);P=V((30,900+66*v,L(40,5.5,u)));setz(j,P,L(.02,.16,u),.02*math.sin(t*2));blick(c,P+VL((-34,-24,7),(-30,-4,1.5+0),sm(u))+V((0,0,max(0,0))),P+V((0,6,1)),-.03);r=an(j,**TWP);r['w']=V((P.x,P.y-12,0));return r
    return f,a,b,6
def s_platsch():
    welt();j=flieger();c=kam(30);a,b=Z['platsch']
    def f(t):
        v=t-a;d=58*(1-math.exp(-v*.85))/.85;y=2000+d;z=1.0+2.9*math.exp(-v*1.1)+.2*math.sin(v*3)*math.exp(-v*.6);ge=math.exp(-v*.85);setz(j,(0,y,z),.13*math.exp(-v*1.5)+.02,.02*math.sin(v*2.2));P=V((0,y,2.5));blick(c,P+VL((-24,46,4.5),(-38,27,9),sm(E(t,a,b))),P+V((0,3,2)),.03);r=an(j,tl=(1,5.75,-2.6),tr=(1,-5.75,-2.6),bug=(6,0,-2.4),heck=(-16,0,-2),h2=(-45,0,-2.5),nase=(18,0,-.5));r['ge']=V((0,0,0));return r
    return f,a,b,6
def rettbau():
    welt();j=flieger();setz(j,(0,2150,1.15),.035,0);rg=random.Random(5);ps=[]
    for s in(1,-1):
        for i in range(23):
            q=rg.uniform(.02,.96);y=2.6+q*12.5;xl=L(3.4,-3.2,q);xt=L(-1.7,-5.0,q);x=L(xl,xt,rg.uniform(.25,.8));ps.append((s*-1*0+x,s*y,L(-.72,.35,q)))
    lw=leute(ps)
    for e in lw:e.parent=j;e.rotation_euler.z=rg.uniform(0,6.3)
    gb=mat('rutsche',(.75,.74,.68),.6)
    for s in(1,-1):
        o=box((1.9,6.0,.5),(13.9,s*4.6,-1.15),gb);bv=o.modifiers.new('b','BEVEL');bv.width=.24;bv.segments=5;o.parent=j
        for e in leute([(13.5+(i%2)*.8,s*(2.7+i*.75),-.95) for i in range(6)]):e.parent=j
    F=[(faehre((0,0,0),0),(-36,2195),(-15.5,2171),-1.15),(faehre((0,0,0),0),(62,2120),(23,2139),2.75),(faehre((0,0,0),0),(-75,2110),(-27,2124),.55),(faehre((0,0,0),0),(-25,2040),(-10.5,2111),1.32)];return j,F
def s_rett():
    j,F=rettbau();c=kam(30);a,b=Z['rett']
    def f(t):
        u=E(t,a,b);setz(j,(0,2150,1.15+.07*math.sin(t*1.1)),.035,.008*math.sin(t*.9));bpy.context.view_layer.update()
        for i,(w,p,q,r) in enumerate(F):v=sm(E(t,a-2,a+4.6+i*.3));w.location=(L(p[0],q[0],v),L(p[1],q[1],v),.1*math.sin(t*1.3+i));w.rotation_euler=(.02*math.sin(t+i),0,r)
        an_=L(.62,1.28,sm(u));R=L(33,47,sm(u));z=V((2,2152,2));blick(c,z+V((math.cos(an_)*R,math.sin(an_)*R,L(7.5,15,u))),z+V((0,0,.5)));return {}
    return f,a,b,3
def s_ende():
    j,F=rettbau();c=kam(30);a,b=Z['ende']
    for i,(w,p,q,r) in enumerate(F):w.location=(*q,0);w.rotation_euler=(0,0,r)
    def f(t):
        u=E(t,a,b);blick(c,VL((40,2085,27),(85,2000,66),sm(u)),VL((-20,2185,12),(-60,2270,20),sm(u)));return {}
    return f,a,b,2
if __name__=='__main__':
    for nm in sys.argv[2].split(','):
        t0=time.time();f,a,b,fps=globals()['s_'+nm]();s=bpy.context.scene;out=f'/home/claude/v3d/rh/{nm}';os.makedirs(out,exist_ok=True);film=sys.argv[1]=='film'
        ts=[a+i/fps for i in range(int((b-a)*fps)+2)] if film else [a+(b-a)*float(x) for x in sys.argv[3].split(',')];A={};t1=time.time()
        for i,t in enumerate(ts):
            r=f(t);bpy.context.view_layer.update();A[i]={'t':t,**{k:[*wcv(s,s.camera,v)][:3] for k,v in r.items()}};still(f'{out}/{"f" if film else "s"}{i:03d}.jpg')
        if film:json.dump(A,open(out+'/an.json','w'))
        print('FERTIG',nm,len(ts),'bau',round(t1-t0,1),'bild',round((time.time()-t1)/len(ts),1),flush=True)

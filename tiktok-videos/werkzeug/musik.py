import subprocess,sys
import os
HIER=os.path.dirname(os.path.abspath(__file__))
src=open(HIER+'/mix.py').read()
pre=src[:src.index('# --- synthetischer Gesang')]
fxs=src[src.index('# --- Effekte'):src.index('# Vinyl')]
post=src[src.index("v,sr=sf.read(f'voice"):]
exec(pre)
import mido
SF='/usr/share/sounds/sf2/FluidR3_GM.sf2';H=np.random.default_rng(5)
D=(['Dm','Bb','F','C'],);CD={'Dm':(38,[62,65,69]),'Bb':(34,[62,65,70]),'F':(41,[60,65,69]),'C':(36,[60,64,67]),'Gm':(43,[62,67,70]),'A':(33,[61,64,69]),'Am':(33,[60,64,69])}
LIFT=['Dm','Bb','F','C'];HOPE=['Bb','C','Dm','F'];DARK=['Dm','Gm','Bb','A'];SAD=['Bb','F','C','Dm']
# (Start, Akkordfolge, Ebenen)
t_=lambda k:TG[k]
TENSE=['Dm','Dm','Bb','A'];TEN2=['Dm','Bb','Gm','A']
def braam(m,d=2.6):
    t=T(d);x=np.zeros(len(t))
    for k,g in((m,1),(m+12,.8),(m+19,.45),(m+24,.35)):
        for q in(-.006,0,.007):x+=g*(2*((hz(k)*(1+q)*t+R.random())%1)-1)
    c=filt(x,420);h=filt(x,2200);e=np.clip(t/.05,0,1)*np.exp(-t*1.25);return np.tanh((c+h*np.exp(-t*3.2)*.8)*1.1)*e
def puls(m,d):
    t=T(d);x=2*((hz(m)*t)%1)-1+.6*np.sign(np.sin(2*np.pi*hz(m-12)*t));return filt(x,[45,520],'band')*np.exp(-t*9)*np.clip(t*400,0,1)
def herz():
    o=np.zeros(int(.6*S))
    for a_,g in((0,1),(.19,.65)):
        t=T(.3);x=np.sin(2*np.pi*(46*t+3*(1-np.exp(-t*30))))*np.exp(-t*13)*g;i=int(a_*S);o[i:i+len(x)]+=x
    return np.tanh(o*1.7)
def steig(d,f0=110,oct_=2.2):
    t=np.linspace(0,1,int(d*S));o=0
    for q in(1,1.5,2.01):
        f=f0*q*2**(oct_*t**1.6);o=o+np.sin(2*np.pi*np.cumsum(f)/S)+.35*np.sign(np.sin(2*np.pi*np.cumsum(f*1.004)/S))
    return filt(o,3800)*t**2.2*.3+nz(d,[900,9000])*t**3*.7
# --- Baukasten fuer neue Musik: in plan.py ueberschreiben (Ebenen x...)
BEAT=.5          # Sekunden pro Schlag
AKK={}           # eigene Akkorde: Name:(Grundton tief 28-45,[3 Akkordtoene 55-72])
ARP=[0,1,2,3,2,1,4,2]  # 16tel: Index in Akkordtoene (3=+Oktave von 0, 4=+Oktave von 1 ...)
ARPART='saege'   # saege | rechteck | glas
BASSR=[(0,.7),(1,.4),(1.5,.4),(2.5,.7),(3.5,.4)]  # Bassrhythmus (Schlag, Laenge)
MOTIV=[[(0,0,1.5),(1.5,2,.5),(2,1,2)],[(0,2,3),(3,1,1)]]  # Takte: (Schlag, Akkordton-Index, Laenge)
DRUM={1:([0],[2],0),2:([0,1.5,2.5],[2],8),3:([0,.75,1.5,2.5,3.25],[1,3],16)} # Kick, Snare, Hats pro Takt
SOLO=60;SOLO2=48;FLAE=50;ZUPF=46 # General-MIDI-Instrumente fuer Motiv, Motiv hoch, Flaeche, Zupfen
ENDE=None        # Schlusstoene (tief, tief, mittel)
MIXX={}
exec(open('plan.py').read());CD.update(AKK)
def synth(m,d,art='saege'):
    t=T(d);f=hz(m)
    if art=='glas':return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*3.01*t)*np.exp(-t*14))*np.exp(-t*6)*np.clip(t*300,0,1)*.8
    x=sum(2*((f*q*t+.3*i)%1)-1 for i,q in enumerate((1,1.006,.994)))/2 if art=='saege' else np.sign(np.sin(2*np.pi*f*t))*.7
    a=filt(x,900);b=filt(x,4200);return (a*.9+b*np.exp(-t*16)*.7)*np.exp(-t*7)*np.clip(t*300,0,1)
def reese(m,d):
    t=T(d);f=hz(m);x=sum(2*((f*q*t)%1)-1 for q in(1,1.011,.99))/2+.8*np.sin(2*np.pi*f*t);return np.tanh(filt(x,380)*1.3)*np.clip(t*200,0,1)*np.clip((d-t)*30,0,1)
SNR=None
MEL={0:[(0,77,1.5),(1.5,76,.5),(2,74,1),(3,69,1)],1:[(0,74,1.5),(1.5,72,.5),(2,70,1.5),(3.5,72,.5)],2:[(0,72,1),(1,77,2),(3,79,1)],3:[(0,76,2.5),(2.5,74,.5),(3,72,1)],4:[(0,81,1.5),(1.5,79,.5),(2,77,1),(3,74,1)],5:[(0,77,1.5),(1.5,79,.5),(2,74,2)],6:[(0,72,.5),(.5,74,.5),(1,77,2),(3,81,1)],7:[(0,79,3),(3,76,1)]}
MEH={0:[(0,74,1.5),(1.5,77,.5),(2,81,2)],1:[(0,79,1.5),(1.5,77,.5),(2,76,2)],2:[(0,77,1),(1,76,1),(2,74,2)],3:[(0,72,1.5),(1.5,74,.5),(2,77,2)],4:[(0,82,2),(2,81,2)],5:[(0,79,1),(1,76,1),(2,79,2)],6:[(0,77,1.5),(1.5,81,.5),(2,86,2)],7:[(0,84,3),(3,81,1)]}
SAM={0:[(0,74,2),(2,77,2)],1:[(0,72,3),(3,69,1)],2:[(0,67,2),(2,72,2)],3:[(0,69,4)],4:[(0,70,1),(1,74,1),(2,77,2)],5:[(0,76,1),(1,72,3)],6:[(0,67,1),(1,69,1),(2,72,2)],7:[(0,74,4)]}
CEL={0:[(0,58,4)],1:[(0,57,3),(3,55,1)],2:[(0,55,4)],3:[(0,53,2),(2,50,2)],4:[(0,62,4)],5:[(0,60,4)],6:[(0,55,2),(2,52,2)],7:[(0,50,4)]}
ST={k:[] for k in('piano','pad','hi','spic','trem','pizz','cel','choir','horn','solo','solo2','flae','zupf')}
def nt(st,t,m,d,v,h=.007):ST[st].append((max(0,t+H.normal(0,h)),int(m),max(.05,d),int(np.clip(v+H.normal(0,3.5),8,126))))
kicks=[];peds=[]
def K(t,v):dr.add(t,KICK,v);kicks.append(t)
t=T(.5);KICK=np.tanh(1.8*np.sin(2*np.pi*(43*t+6.5*(1-np.exp(-t*28))))*np.exp(-t*6));KICK[:150]+=nz(150/S,2500,'high')*.18
t=T(1.1);TAI=np.tanh(1.6*(np.sin(2*np.pi*(62*t+3.5*(1-np.exp(-t*22))))*np.exp(-t*4.2)+nz(1.1,[120,1400])*np.exp(-t*11)*.5))
t=T(.3);CLP=nz(.3,[900,7500])*(np.exp(-t*22)+.6*np.exp(-np.maximum(0,t-.012)*30)*(t>.012));CLP/=abs(CLP).max()
t=T(.06);HH=nz(.06,7500,'high')*np.exp(-t*80);HH/=abs(HH).max()
t=T(.04);TICK=np.sin(2*np.pi*2100*t)*np.exp(-t*190)+nz(.04,[2500,7000])*np.exp(-t*260)*.5
def subn(m,d):
    t=T(d);return np.tanh(1.5*np.sin(2*np.pi*hz(m)*t))*np.clip(t*40,0,1)*np.clip((d-t)*8,0,1)*np.exp(-t*.35)
def sw(d):t=np.linspace(0,1,int(d*S));return nz(d,5500,'high')*t**3
for (a,pr,ly),(b,_,ly2) in zip(SEC,SEC[1:]):
    ls=ly.split();nb=max(2,2*round((b-a)/(BEAT*2)));bt=(b-a)/nb
    if abs(b-GO)<1e-6:b_end=PH-.05
    else:b_end=b
    lv=next((int(x[2]) for x in ls if x[:2]=='dr'),None)
    mset=MEH if pr is HOPE else SAM if pr is SAD else MEL
    for bar in range((nb+3)//4):
        t0=a+bar*4*bt;ln=min(4,nb-bar*4);root,ch=CD[pr[bar%4]];i8=bar%8;q=(bar*4)/nb
        if t0>=b_end:continue
        peds.append(t0);d=min(ln*bt,b_end-t0)
        ok=lambda x:x<ln-1e-6 and t0+x*bt<b_end-.05
        cres=1+.25*q
        if 'p0' in ls:
            nt('piano',t0,root+12 if root<41 else root,d,48);nt('piano',t0+.01,ch[0],d,40);nt('piano',t0+.02,ch[2],d,40)
            for(x,m,l) in (SAM if pr is SAD else CEL)[i8]:
                if ok(x):nt('piano',t0+x*bt,m if pr is SAD else m+12,l*bt,64,.012)
        if 'p1' in ls or 'p1s' in ls:
            g=.8 if 'p1s' in ls else 1;nt('piano',t0,root+12 if root<40 else root,d,62*g);
            if 'oct' in ls:nt('piano',t0,root,d,78)
            pat=[ch[0]-12,ch[2]-12,ch[0],ch[1],ch[2],ch[1],ch[0],ch[2]-12]
            for i in range(8):
                if ok(i*.5):nt('piano',t0+i*.5*bt,pat[i],bt*.9,(58 if i%4==0 else 47)*g*cres)
        if 'mel' in ls or 'p1s' in ls:
            for x,m,l in mset[i8]:
                if ok(x):
                    nt('piano',t0+x*bt,m,l*bt,84 if 'oct' in ls else 74)
                    if 'oct' in ls:nt('piano',t0+x*bt,m+12,l*bt,80);
        if 'pad' in ls:
            for m in [ch[0]-12]+ch:nt('pad',t0,m,d+.1,66*cres,.004)
        if 'hi' in ls:
            for x,m,l in mset[i8]:
                if ok(x):nt('hi',t0+x*bt,m,l*bt+.08,86);nt('hi',t0+x*bt,m-12,l*bt+.08,74)
        if 'spic' in ls:
            sp=[ch[0],ch[1],ch[2],ch[1],ch[0],ch[2],ch[1],ch[2]]*2
            for i in range(16):
                if ok(i*.25):nt('spic',t0+i*.25*bt,sp[i]-(0 if i%4 else 12),bt*.16,(86 if i%4==0 else 62)*(.7+.5*q),.004)
        if 'trem' in ls:
            for m in(ch[0],ch[1],ch[2]-12):nt('trem',t0,m,d+.1,58+34*q,.004)
        if 'lowp' in ls:
            nt('piano',t0,root,d,72);nt('piano',t0,root+12 if root<38 else root-12,d,66)
            if ok(2.5):nt('piano',t0+2.5*bt,root+12,bt,56)
        w=lambda n_:n_ in ls
        if w('puls') or w('puls1'):
            for i in range(16):
                if ok(i*.25) and (w('puls') or i%2==0):ba.add(t0+i*.25*bt,puls(root if root>36 else root+12,min(.24,bt*.3)),(.95 if i%4==0 else .55)*(1 if w('puls') else .7))
        if w('ost') or w('ost1'):
            r_=ch[0]-12 if ch[0]>61 else ch[0];mo=[0,0,1,0,3,0,1,-1]*2
            for i in range(16):
                if ok(i*.25) and (w('ost') or i%2==0):
                    nt('spic',t0+i*.25*bt,r_+mo[i],bt*.15,(104 if i%4==0 else 70)*(.75+.35*q),.003)
                    if i%4==0:nt('spic',t0+i*.25*bt,r_-12,bt*.2,100,.003)
        if w('clu') or w('clu1'):
            for m,v in((74,1),(75,.9),(81,.7)):nt('trem',t0,m,d+.1,(44+50*q if w('clu') else 30+18*q)*v,.004)
        if w('herz'):
            for x in(0,2):
                if ok(x):dr.add(t0+x*bt,herz(),.85)
        if w('note'):
            nt('piano',t0,root,d,70);
            if ok(1.5):nt('piano',t0+1.5*bt,74 if bar%2==0 else 75,d,52)
            if ok(2.5):nt('piano',t0+2.5*bt,81 if bar%4<2 else 73,d,44)
        tl=next((int(x[4]) for x in ls if x[:4]=='toms'),0)
        if tl:
            pat={1:[(0,.7),(2.5,.45)],2:[(0,.85),(1.5,.45),(2,.6),(3.5,.5)],3:[(0,1),(.75,.5),(1.5,.6),(2,.9),(2.75,.5),(3,.6),(3.5,.7),(3.75,.6)]}[tl]
            for x,g_ in pat:
                if ok(x):dr.add(t0+x*bt,TAI,g_*1.05,(-1)**int(x*4)*.15);rv.add(t0+x*bt,TAI,.28*g_)
            if tl>=2:
                for x in(1,3):
                    if ok(x):dr.add(t0+x*bt,CLP,.22);rv.add(t0+x*bt,CLP,.2)
        if w('braam') and bar==0:fx.add(t0,braam(26 if root>33 else 26),.55);rv.add(t0,braam(26),.3)
        if 'xbraam' in ls and bar==0:fx.add(t0,braam(root if root<36 else root-12),.55);rv.add(t0,braam(root if root<36 else root-12),.3)
        tone=lambda i:ch[i%3]+12*(i//3)
        if 'xarp' in ls or 'xarp1' in ls:
            for i in range(16):
                if ok(i*.25) and ('xarp' in ls or i%2==0):
                    x=synth(tone(ARP[i%len(ARP)]),bt*.9,ARPART);g_=(.42 if i%4==0 else .28)*cres*(1 if 'xarp' in ls else .7);ba.add(t0+i*.25*bt,x,g_,.45*(-1)**i);rv.add(t0+i*.25*bt,x,g_*.35)
        if 'xbass' in ls:
            for x,l in BASSR:
                if ok(x):ba.add(t0+x*bt,reese(root,l*bt),.8)
        if 'xorg' in ls:ba.add(t0,reese(root,d),.45)
        if 'xmot' in ls or 'xmot2' in ls:
            for x,i,l in MOTIV[bar%len(MOTIV)]:
                if ok(x):
                    if 'xmot' in ls:nt('solo',t0+x*bt,tone(i)-12,l*bt*.95,92)
                    if 'xmot2' in ls:nt('solo2',t0+x*bt,tone(i)+12,l*bt*.95,92);nt('solo2',t0+x*bt,tone(i),l*bt*.95,80)
        if 'xflae' in ls:
            for m in [ch[0]-12]+ch:nt('flae',t0,m,d+.1,76*cres,.004)
        if 'xzupf' in ls:
            for i in range(8):
                if ok(i*.5):nt('zupf',t0+i*.5*bt,tone(ARP[i%len(ARP)]),bt*.9,(92 if i%4==0 else 66)*cres)
        xd=next((int(x[3]) for x in ls if x[:3]=='xdr'),0)
        if xd:
            kk,sn,hh=DRUM[xd]
            for x in kk:
                if ok(x):K(t0+x*bt,.85 if xd>1 else .6)
            for x in sn:
                if ok(x):dr.add(t0+x*bt,CLP,.42);rv.add(t0+x*bt,CLP,.25);dr.add(t0+x*bt,TAI,.25)
            for i in range(hh):
                if ok(i*4/hh):dr.add(t0+i*4/hh*bt,HH,.15 if i%4==2 else .08,.3)
        if 'pizz' in ls:
            for x,k in((0,0),(.75,1),(1.5,2),(2,1),(2.75,2),(3.5,1)):
                if ok(x):nt('pizz',t0+x*bt,ch[k]+(12 if k==2 else 0),.3,72)
        if 'cel' in ls:
            for x,m,l in CEL[i8]:
                if ok(x):nt('cel',t0+x*bt,m,min(l*bt+.1,b_end-t0-x*bt+.1),80)
        if 'choir' in ls:
            for m in ch+[ch[0]+12]:nt('choir',t0,m,d+.1,80,.004)
        if 'horn' in ls:
            for m in(ch[0]-12,ch[2]-12,ch[1]):nt('horn',t0,m,d*.95,74*cres,.004)
        if 'sub' in ls:ba.add(t0,subn(root if root>33 else root+12 if root<30 else root,d),.5)
        if 'tick' in ls:
            for i in range(8):
                if ok(i*.5):dr.add(t0+i*.5*bt,TICK,.2 if i%2==0 else .11,.3*(-1)**i)
        if lv is not None:
            if lv==0 and bar%2==0:dr.add(t0,TAI,.4);rv.add(t0,TAI,.15)
            if lv>=1:
                for x in((0,2.5) if bar%2==0 else (0,1.5,2.5)):
                    if ok(x):K(t0+x*bt,.55 if lv==1 else .8)
            if lv>=1:
                for x in(1,3) if lv>=2 else (3,):
                    if ok(x):dr.add(t0+x*bt,CLP,.2 if lv==1 else .36);rv.add(t0+x*bt,CLP,.16)
            if lv>=2:
                for i in range(8):
                    if ok(i*.5):dr.add(t0+i*.5*bt,HH,.1 if i%2==0 else .15,.3)
            if lv>=3:
                for x,g in((0,.75),(1.75,.35),(2,.55),(3.5,.4),(3.75,.5)):
                    if ok(x):dr.add(t0+x*bt,TAI,g,-.15);rv.add(t0+x*bt,TAI,.25*g)
    # Anlauf in die naechste, groessere Passage
    nlv=next((int(x[2]) for x in ly2.split() if x[:2]=='dr'),0)
    if nlv>=2 and nlv>(lv or 0) and abs(b-GO)>.1:dr.add(b-1.1,sw(1.1),.2)
    if nlv>=2 and nlv>(lv or 0):dr.add(b,nz(2.4,4800,'high')*np.exp(-T(2.4)*2),.18)
# Anstiege vor den Schockmomenten
for b_,d_,g_ in ANSTIEG:fx.add(b_-d_,steig(d_),g_)
for x in(.0,.95):fx.add(PH+.25+x,herz(),.9)
te=SEC[-1][0];fx.add(te,braam((ENDE or [26])[0],2.9),.7);rv.add(te,braam((ENDE or [26])[0]),.3);dr.add(te,TAI,1)
# Schlussakkord
te=SEC[-1][0]
for m,v in zip(ENDE or (26,38,50),(90,84,60)):nt('piano',te,m,2.8,v)
for m in(() if ENDE else (74,75,81)):nt('trem',te,m,1.6,60)
peds.append(te)
def stem(name,prog,bank=0):
    ev=[]
    for t,m,d,v in ST[name]:ev.append((t,1,m,v));ev.append((t+d,0,m,0))
    if name=='piano':
        for p in peds:ev.append((max(0,p-.03),-1,64,0));ev.append((p+.05,2,64,110))
    ev.sort(key=lambda e:(e[0],e[1]));mf=mido.MidiFile(ticks_per_beat=480);tr=mido.MidiTrack();mf.tracks.append(tr);tr.append(mido.Message('program_change',program=prog));tr.append(mido.Message('control_change',control=7,value=110));l=0
    for t,k,a_,b_ in ev:
        tk=int(round(t*960));dt=max(0,tk-l);l=max(l,tk)
        tr.append(mido.Message('note_on',note=a_,velocity=b_,time=dt) if k==1 else mido.Message('note_off',note=a_,time=dt) if k==0 else mido.Message('control_change',control=a_,value=b_,time=dt))
    mf.save(f'st_{name}.mid');subprocess.run(['fluidsynth','-ni','-q','-R','0','-C','0','-g','.7','-r',str(S),'-F',f'st_{name}.wav',SF,f'st_{name}.mid'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    x,_=sf.read(f'st_{name}.wav');x=x.T.astype(np.float32);N2=n+S*6;x=np.pad(x[:,:N2],((0,0),(0,max(0,N2-x.shape[1]))))
    act=np.abs(x).max(0)>.003;x/=np.sqrt((x[:,act]**2).mean())+1e-9;return x
MIX={'piano':(0,1.0,.35),'pad':(48,.62,.5),'hi':(48,.62,.5),'spic':(48,.72,.22),'trem':(44,.38,.5),'pizz':(45,.3,.4),'cel':(42,.6,.6),'choir':(52,.4,.6),'horn':(60,.36,.5)}
MIX.update({'solo':(SOLO,.8,.5),'solo2':(SOLO2,.6,.5),'flae':(FLAE,.6,.5),'zupf':(ZUPF,.6,.35)});MIX.update(MIXX)
inst=np.zeros((2,n+S*6),dtype=np.float32);send=np.zeros_like(inst)
for k,(pg,g_,r_) in MIX.items():
    if not ST[k]:continue
    x=stem(k,pg)
    if k!='piano':x=np.stack([filt(c,110,'high') for c in x])
    inst+=x*g_*.1;send+=x*g_*r_*.1;print(k,len(ST[k]))
exec(fxs.replace("dr.add(GO,nz(3","fx.add(GO,nz(3"))
Lr=int(2.9*S);tt=np.arange(Lr)/S;ir=np.stack([filt(R.standard_normal(Lr),6000)*np.exp(-tt*2.3)*np.clip(tt/.015,0,1) for _ in(0,1)]);ir/=np.sqrt((ir**2).sum(1,keepdims=True))
wet=np.stack([fftconvolve(rv.b[c]+send[c],ir[c])[:rv.b.shape[1]] for c in(0,1)]);wet=filt(wet,200,'high')
mg=np.ones(rv.b.shape[1]);i,j_=int((PH-.02)*S),int(GO*S);f=int(.18*S);mg[i:j_]=0;mg[i-f:i]=np.linspace(1,0,f)
sc=np.ones(dr.b.shape[1])
for k in kicks:
    i=int(k*S);m=int(.26*S);x=(.55+.45*np.linspace(0,1,m))[:max(0,len(sc)-i)];sc[i:i+m]=np.minimum(sc[i:i+m],x)
music=((dr.b*.5+ba.b*.5*sc+inst*1.15*(.5+.5*sc)+wet*.95)*mg)[:,:n]
post=post.replace('out=ml*duck','gg=g;gv=np.ones(ml.shape[1]);\nfor a_,b_,c_ in LEISE:gv[int(a_*S):int(b_*S)]=c_\ngv=sosfiltfilt(butter(1,4/(S/2),output="sos"),gv);ml=ml*gv;ml=np.stack([c-.6*gg*filt(c,[900,4200],"band") for c in ml]);out=ml*duck').replace("sf.write(f'raw_{nm}.wav'","sf.write('raw_s.wav'").replace('*.155','*MG').replace('duck=1-.5*g','duck=1-.64*g')
MG=.112;exec(post);sf.write('nur_musik_s.wav',(ml/abs(ml).max()*.9).T,S)
for (a,_,ly),(b,_,_) in zip(SEC,SEC[1:]):print(f'{a:6.1f}-{b:6.1f} {20*np.log10(np.sqrt((ml[:,int(a*S):int(b*S)]**2).mean())+1e-9):6.1f} dB  {ly}')

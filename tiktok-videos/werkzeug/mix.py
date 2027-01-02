import sys,numpy as np,json,soundfile as sf
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve,resample_poly
nm=sys.argv[1];S=48000;J=json.load(open(f'time_{nm}.json'));END=J['end']+3.2;n=int(END*S);R=np.random.default_rng(11)
TG={};FI={};LN={}
for l in J['lines']:
    FI.setdefault(l['sc'],l['t']);LN.setdefault(l['sc'],[]).append(l)
    for w in l['words']:
        if w['tag']:TG[l['sc']+w['tag']]=w['t']
GO=[l for l in LN['quiet'] if any(w['tag']=='nothing' for w in l['words'])][0];PH=GO['t'];GO=GO['e']+.06
BT=60/72;BAR=4*BT;T=lambda d:np.arange(int(d*S))/S;hz=lambda m:440*2**((m-69)/12)
def filt(x,f,k='low',o=2):return sosfilt(butter(o,np.array(f)/(S/2),k,output='sos'),x)
class Bus:
    def __init__(s):s.b=np.zeros((2,n+S*6),dtype=np.float32)
    def add(s,t,x,v=1,p=0):
        i=int(t*S)
        if i<0:x=x[-i:];i=0
        x=x[:max(0,s.b.shape[1]-i)];s.b[0,i:i+len(x)]+=x*v*np.cos((p+1)*np.pi/4)*1.2;s.b[1,i:i+len(x)]+=x*v*np.sin((p+1)*np.pi/4)*1.2
dr,ba,mu,vx,fx,rv=[Bus() for _ in range(6)]
nz=lambda d,f,k='band':filt(R.standard_normal(int(d*S)),f,k)
# --- synthetischer Gesang (additiv mit Formanten), eigene Melodie
FM={'a':((820,1,130),(1220,.55,160),(2850,.22,260),(3900,.1,350)),'o':((480,1,110),(860,.6,130),(2700,.12,260),(3600,.05,300)),'u':((340,1,90),(780,.35,120),(2500,.07,250),(3500,.03,300)),'e':((560,1,110),(1850,.4,190),(2650,.25,260),(3800,.09,300))}
def vox(m,d,v='a',v2=None,frm=None,a=.09,r=.35):
    t=T(d);o=np.zeros(len(t))
    g=np.full(len(t),float(m));
    if frm:g=m+(frm-m)*np.exp(-t*16)
    for det,am in((0,1),(.07,.6),(-.08,.6)):
        vib=.16*np.sin(2*np.pi*(5.1+det*4)*t+R.random()*6)*np.clip((t-.25)/.5,0,1);f=440*2**((g+det+vib-69)/12);ph=2*np.pi*np.cumsum(f)/S;f0=hz(m);x=np.clip(t/d,0,1)
        for k in range(1,int(7000/f0)+1):
            e=lambda F:sum(q*np.exp(-.5*((k*f0-c)/w)**2) for c,q,w in F)+.012
            A=e(FM[v]);A=A if not v2 else A*(1-x)+e(FM[v2])*x
            o+=am*A*np.sin(k*ph+k*.7)/k**.35
    o+=nz(d,[2500,8000])*.05*abs(o).max()
    return o/abs(o).max()*np.clip(t/a,0,1)**1.3*np.clip((d-t)/r,0,1)
cache={}
def V(*k):
    if k not in cache:cache[k]=vox(*k)
    return cache[k]
# Phrase ueber 4 Takte (Schlag, Note, Dauer in Schlaegen, Vokal, Zielvokal, Gleitton)
PHR=[(0,72,1.6,'a','o',70),(1.75,75,.7,'o',None,None),(2.5,80,1.4,'a','o',77),(4,79,1.1,'e','a',75),(5.25,75,.6,'o',None,None),(6,72,1.9,'a','u',75),(8,77,1.6,'a','o',75),(9.75,75,.7,'o',None,None),(10.5,72,1.4,'a','o',None),(12,70,1.2,'o','a',72),(13.5,72,.5,'a',None,None),(14,75,1.9,'a','u',79)]
CHO=[(.0,),(.5,),(.75,)]
CH=[(29,[53,60,63,67,72]),(25,[53,56,60,63,68]),(32,[51,56,60,63,70]),(27,[51,55,58,65,70])]
def saw(m,d,cut,a=.4,r=.8):
    t=T(d);x=sum(2*((hz(m)*(1+q)*t+R.random())%1)-1 for q in(-.005,-.0015,.0025,.006));return filt(x,cut)*np.clip(t/a,0,1)*np.clip((d-t)/r,0,1)/4
def keys(m,d=2.4):
    t=T(d);f=hz(m);return (np.sin(2*np.pi*f*t+1.1*np.exp(-t*5)*np.sin(2*np.pi*f*t))+.25*np.sin(4*np.pi*f*t)*np.exp(-t*4))*np.exp(-t*1.7)*np.clip(t*300,0,1)
t=T(.45);KICK=np.tanh(1.9*np.sin(2*np.pi*(44*t+6*(1-np.exp(-t*30))))*np.exp(-t*6.5));KICK[:150]+=nz(150/S,2500,'high')*.2
t=T(.4);SN=nz(.4,[700,8000])*np.exp(-t*13)+.5*np.sin(2*np.pi*190*t)*np.exp(-t*22);SN/=abs(SN).max()
t=T(.07);HH=nz(.07,7000,'high')*np.exp(-t*65);HH/=abs(HH).max()
t=T(.4);OH=nz(.4,6500,'high')*np.exp(-t*9);OH/=abs(OH).max()
def b808(m,d):
    t=T(d);f=hz(m)*(1+.8*np.exp(-t*50));return np.tanh(2*np.sin(2*np.pi*np.cumsum(f)/S))*np.exp(-t*.9)*np.clip((d-t)*25,0,1)*np.clip(t*500,0,1)
# --- Energie je Zeit
SEC=[(0,0),(TG['hooktoday']-.05,2),(FI['steves']-.3,1),(TG['twoboom'],2),(FI['mac']-.3,1.5),(FI['fired']-.3,1),(TG['firedno'],0),(FI['wild']-.3,.5),(FI['fall']-.3,0),(TG['backback'],1.5),(FI['imac']-.3,2),(FI['phone']-.3,1),(TG['phoneone']-2.3,-1),(GO,3),(FI['loss']-.4,0),(TG['trilwrong'],1.5),(TG['trilt1']-.3,2),(TG['trilt5'],3),(FI['end']-.3,1),(J['end']-.1,-2)]
def en(t):
    e=0
    for a,b in SEC:
        if t>=a-1e-6:e=b
    return e
kicks=[]
def K(t,v=.9):dr.add(t,KICK,v);kicks.append(t)
b0=-int(GO/BAR)-1
for b in range(b0,int((END-GO)/BAR)+1):
    t0=GO+b*BAR;root,ch=CH[b%4]
    for q in range(16):
        t=t0+q*BT/4;e=en(t)
        if t<0 or e<=-1:continue
        beat=q/4
        if e>=1:
            if beat in((0,2.5) if b%2==0 else (0,1.75,2.75)):K(t);ba.add(t,b808(root,min(1.1*BT*(2.4 if beat==0 else 1.3),max(.2,2.4))),.6)
            if beat==2:dr.add(t,SN,.55);rv.add(t,SN,.3)
            if q%2==0:dr.add(t+(.018 if q%4 else 0),HH,.2 if q%4==0 else .13,.3)
            if e>=2 and b%2 and q==14:
                for i in range(3):dr.add(t+i*BT/6,HH,.11+.03*i,-.3)
            if e>=2 and q==10:dr.add(t,OH,.1,-.3)
        elif e==.5 and beat==0:ba.add(t,b808(root,2.2),.35)
    e=en(max(0,t0+.02))
    if t0>-BAR and e>-1:
        for i,m in enumerate(ch):mu.add(t0,saw(m,BAR+.8,1100 if e<2 else 2000),.13,(i-2)*.35)
        for i,(q,k) in enumerate(((0,0),(1.5,2),(2,3),(3,4),(3.5,1))):
            if en(max(0,t0+q*BT))>-1:x=keys(ch[k]+12);mu.add(t0+q*BT,x,.11,(-1)**i*.4);rv.add(t0+q*BT,x,.07)
for c in range(b0//4-1,int((END-GO)/BAR/4)+1):
    for q,m,d,v,v2,fr in PHR:
        t=GO+c*4*BAR+q*BT;e=en(max(0,t))
        if t<-.5 or e<=-1:continue
        g={0:.24,.5:.2,1:.13,1.5:.17,2:.22,3:.3}[e]
        x=V(m,round(d*BT+.35,3),v,v2,fr);vx.add(t,x,g*.55,np.sin(q)*.35);rv.add(t,x,g*1.25)
        if e>=2:
            y=V(m-12,round(d*BT+.35,3),'o','a',None);vx.add(t,y,g*.3,-np.sin(q)*.4);rv.add(t,y,g*.5)
            if d>1.3:   # zerhackte Wiederholung
                z=x[int(.1*S):int(.1*S)+int(BT/4*S*.8)].copy();z*=np.minimum(1,np.minimum(np.arange(len(z)),np.arange(len(z))[::-1])/300)
                for i in range(2):vx.add(t+d*BT+(i+.5)*BT/4,z,g*.35,(-1)**i*.5)
# grosse Chor-Wand beim Drop
for m,p in((60,-.6),(67,.6),(72,-.2),(75,.3),(80,0)):x=V(m,5.5,'a','o',m-2);rv.add(GO,x,.3);vx.add(GO,x,.13,p)
# --- Effekte
def click(v=0):
    o=np.zeros(int(.16*S));
    for t0,a,f in((0,1,3200+v*350),(.062,.6,2500+v*300)):
        t=T(.03);x=(nz(.03,[1400,11000])*np.exp(-t*420)*.9+np.sin(2*np.pi*f*t)*np.exp(-t*330)*.6+np.sin(2*np.pi*420*t)*np.exp(-t*140)*.35)*a;i=int(t0*S);o[i:i+len(x)]+=x
    return o/abs(o).max()
def whoosh(d=.7):
    t=np.linspace(0,1,int(d*S));return (nz(d,[250,1500])*(1-t)+nz(d,[1500,8000])*t)*np.where(t<.6,(t/.6)**2.5,((1-t)/.4)**1.5)*.9
def impact():
    t=T(2.2);return np.tanh(1.8*np.sin(2*np.pi*(33*t+9*(1-np.exp(-t*14))))*np.exp(-t*2))+nz(2.2,[150,4000])*np.exp(-t*6)*.35
def ding():
    t=T(1.3);return sum(np.sin(2*np.pi*f*t)*a*np.exp(-t*q) for f,a,q in((1396.9,1,4.5),(2093,.6,6),(2793,.35,8),(4186,.15,11)))*.45
ev=json.load(open('events.json'));POPS=[TG[k] for k in ev['click']]
for i,t in enumerate(sorted(POPS)):fx.add(t-.02,click(i%3),.5,(-1)**i*.12);rv.add(t-.02,click(i%3),.05)
for k in ev['ding']:fx.add(TG[k]+.03,ding(),.2,.15);rv.add(TG[k]+.03,ding(),.14)
for k in ev['hit']:fx.add(TG[k]-.02,impact(),.5)
for s,t in FI.items():
    if s!='hook':fx.add(t-.72,whoosh(.8),.33,-.2);rv.add(t-.72,whoosh(.8),.08)
d=2.1;t=np.linspace(0,1,int(d*S));fx.add(PH-d-.02,nz(d,[500,9000])*t**2.3*.8+.25*np.sin(2*np.pi*np.cumsum(150*5**t)/S)*t**2,.45)
fx.add(GO,impact(),1);rv.add(GO,impact(),.4);dr.add(GO,nz(3,4500,'high')*np.exp(-T(3)*1.6),.25)


def donner(d=3.2):
    t=T(d);return np.tanh(3*nz(d,420,'low')*np.exp(-t*1.5))*(1+.5*np.sin(2*np.pi*3.1*t))*.8+nz(d,[900,6000])*np.exp(-t*14)*.9
exec(open('sfx.py').read())
# Vinyl
cr=np.zeros(n+S*6);idx=R.integers(0,n,int(END*3));cr[idx]=R.standard_normal(len(idx));mu.add(0,filt(cr,[1200,7000],'band'),.16);mu.add(0,nz(END,[300,5000]),.006)
# Hall
Lr=int(3.6*S);tt=np.arange(Lr)/S;ir=np.stack([filt(R.standard_normal(Lr),5200)*np.exp(-tt*1.75)*np.clip(tt/.02,0,1) for _ in(0,1)]);ir/=np.sqrt((ir**2).sum(1,keepdims=True))
wet=np.stack([fftconvolve(rv.b[c],ir[c])[:rv.b.shape[1]] for c in(0,1)]);wet=filt(wet,220,'high')
def mute(a,b):  # Stille vor dem Drop
    g=np.ones(rv.b.shape[1]);i,j=int(a*S),int(b*S);f=int(.12*S);g[i:j]=0;g[i-f:i]=np.linspace(1,0,f);return g
mg=mute(PH-.02,GO)
sc=np.ones(dr.b.shape[1])
for k in kicks:
    i=int(k*S);m=int(.32*S);x=(.35+.65*np.linspace(0,1,m)**1.3)[:max(0,len(sc)-i)];sc[i:i+m]=np.minimum(sc[i:i+m],x)
music=((dr.b*.8+ba.b*(.6+.4*sc)*.68+(mu.b*.95+vx.b*1.1)*(.35+.65*sc)+wet*1.05*(.5+.5*sc))*mg)[:,:n]
v,sr=sf.read(f'voice_{nm}.wav');v=resample_poly(v,2,1) if sr==24000 else v;v=v[:n];v=np.pad(v,(0,n-len(v)));v=sosfiltfilt(butter(2,70/(S/2),'high',output='sos'),v)
v=v+.18*filt(v,[110,240],'band')+.22*filt(v,4200,'high')
env=np.sqrt(np.clip(sosfiltfilt(butter(1,10/(S/2),output='sos'),v**2),1e-9,None));v=v*(np.maximum(env,.04)/.1)**-.28;v/=abs(v).max()
g=np.clip(sosfiltfilt(butter(1,2.2/(S/2),output='sos'),(env>.015).astype(float)),0,1);duck=1-.5*g
k=int(.5*S);room=ir[:,:k]*np.exp(-np.arange(k)/S*9);room/=np.sqrt((room**2).sum(1,keepdims=True));vw=np.stack([fftconvolve(v,room[c])[:n] for c in(0,1)])
ml=music/np.sqrt((music[:,int(GO*S):int((GO+12)*S)]**2).mean())*.155
out=ml*duck+fx.b[:,:n]*.5+v*.86+vw*.045
out=np.tanh(out*1.02);k=int(1.6*S);out[:,-k:]*=np.linspace(1,0,k)**1.2
sf.write(f'raw_{nm}.wav',out.T,S);print('Laenge',n/S,'Drop',GO)

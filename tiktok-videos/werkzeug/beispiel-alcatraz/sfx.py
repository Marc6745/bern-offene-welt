def r_(a,b,v,f,an=.5,ab=.4):
    d=b-a;t=T(d);fx.add(a,nz(d,f)*(.7+.3*np.sin(2*np.pi*.23*t))*np.clip(t/an,0,1)*np.clip((d-t)/ab,0,1),v)
r_(0,FI['plan']-.2,.045,[150,1400]);r_(FI['nacht'],PH,.03,[150,1200])
RB=np.random.default_rng(3)
def kratz(a,b):
    k=a
    while k<b:
        t=T(.16);x=nz(.16,[1800,7000])*np.sin(np.pi*t/.16)*(.6+.4*np.sin(2*np.pi*60*t));fx.add(k,x,.05,RB.random()-.5);rv.add(k,x,.05);k+=.27+RB.random()*.06
kratz(TG['hookspoon']+.15,TG['hookspoon']+.9);kratz(TG['planwall']-1.1,TG['planwall']+1.2)
def dumpf(b,v):
    t=T(.4);x=np.sin(2*np.pi*(95*t+4*(1-np.exp(-t*30))))*np.exp(-t*13)+nz(.4,[200,1500])*np.exp(-t*40)*.5;fx.add(b,x,v);rv.add(b,x,v*.5)
for k,d in enumerate((.35,.62,.8)):dumpf(TG['morgenroll']+d,.3/(k+1))
# Sirene am Morgen
a=TG['morgenroll']+1.1;t=T(2.2);f=420+260*np.sin(np.pi*t/2.2)**2;x=sum(np.sin(2*np.pi*np.cumsum(f*q)/S)/q for q in(1,2,3))*np.clip(t/.2,0,1)*np.clip((2.2-t)/.5,0,1);fx.add(a,x,.022);rv.add(a,x,.04)
# Moewen
for k in range(2):
    b=FI['start']+.3+k*1.7
    for q in range(3):
        t=T(.28);f=1500-500*t/.28+200*np.sin(2*np.pi*9*t);x=np.sin(2*np.pi*np.cumsum(f)/S)*np.sin(np.pi*t/.28);fx.add(b+q*.33,x,.016,.5-k);rv.add(b+q*.33,x,.03)

def r_(a,b,v,f,an=.5,ab=.4):
    d=b-a;t=T(d);fx.add(a,nz(d,f)*np.clip(t/an,0,1)*np.clip((d-t)/ab,0,1),v)
r_(0,FI['start']-.2,.05,[200,1500]);r_(TG['regenrain']-.5,PH,.028,[2200,9000]);r_(TG['regenrain']+1,PH,.05,[120,1100],1.2)
fx.add(TG['regenrain']+.3,donner(),.16);rv.add(TG['regenrain']+.5,donner(),.1)
RB=np.random.default_rng(3)
for k in range(int((FI['raus']-GO)/1.25)):
    t=T(.25);f0=1300+RB.random()*500;x=np.sin(2*np.pi*(f0*t+1500*t*t))*np.exp(-t*26);b=GO+.4+k*1.25;fx.add(b,x,.05,RB.random()-.5);rv.add(b,x,.13)
def blase(f0,d=.09):
    t=T(d);return np.sin(2*np.pi*(f0*t+f0*5*t*t))*np.sin(np.pi*t/d)
for a,b in((TG['tagedivers']-.6,TG['tagedivers']+1),(TG['weitunder']-.3,FI['raus']-.3)):
    for k in range(int((b-a)/.32)):
        x=blase(260+RB.random()*420);fx.add(a+k*.32+RB.random()*.2,x,.08,RB.random()*1.4-.7);rv.add(a+k*.32,x,.07)

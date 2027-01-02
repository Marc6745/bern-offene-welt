def wind(a,b,v,f=(250,2200)):
    d=b-a;t=T(d);fx.add(a,nz(d,list(f))*(.65+.35*np.sin(2*np.pi*.37*t))*np.clip(t/.5,0,1)*np.clip((d-t)*3,0,1),v)
wind(0,FI['berg']-.2,.07);wind(FI['berg']-.2,FI['seil'],.03);wind(FI['seil']-.2,PH,.065);wind(FI['kriech'],J['end'],.025)
def knack(b,v):
    t=T(.14);fx.add(b,nz(.14,[700,6000])*np.exp(-t*45),v);rv.add(b,nz(.14,[700,6000])*np.exp(-t*45),v*.5)
knack(TG['unfallsnap']+.3,.3)
t=T(.5);fx.add(PH+.02+(GO-PH)*.86,nz(.5,[1800,8000])*np.exp(-t*11),.3);rv.add(PH+(GO-PH)*.86,nz(.5,[1800,8000])*np.exp(-t*11),.3)
fx.add(TG['spaltecrev']+.7,donner(),.16)
RB=np.random.default_rng(3)
for k in range(8):
    b=TG['spaltecrev']+.6+RB.random()*1.2;t=T(.2);f=900+RB.random()*2500;fx.add(b,np.sin(2*np.pi*f*t)*np.exp(-t*22),.03,RB.random()*1.4-.7);rv.add(b,np.sin(2*np.pi*f*t)*np.exp(-t*22),.06)

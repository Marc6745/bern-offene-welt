for k in(0,.55):fx.add(TG['schifftorp']+1.0+k,donner(),.3);rv.add(TG['schifftorp']+1.0+k,donner(),.1)
def meer(a,b,v):
    d=b-a;t=T(d);fx.add(a,nz(d,[150,1600])*(.55+.45*np.sin(2*np.pi*.21*t))*np.clip(t/.6,0,1)*np.clip((d-t)*3,0,1),v)
meer(0,PH,.06);meer(GO-.05,J['end'],.055)
a=TG['leerrain']-.4;d=FI['haken']-a;t=T(d);fx.add(a,nz(d,[2500,9000])*np.clip(t/.4,0,1)*np.clip((d-t)*3,0,1),.035)
RB=np.random.default_rng(3)
for b in(TG['hakenfish'],TG['haishark'],TG['haishark']+.5,TG['haishark']+1.1):
    t=T(.5);fx.add(b,nz(.5,[500,5000])*np.exp(-t*9)*np.clip(t*60,0,1),.14)
# Moewen nahe der Kueste
for k,b in enumerate((FI['land']+.1,FI['land']+1.5,FI['ende']+.2)):
    for q in range(3):
        t=T(.28);f=1500-500*t/.28+200*np.sin(2*np.pi*9*t);x=np.sin(2*np.pi*np.cumsum(f)/S)*np.sin(np.pi*t/.28);fx.add(b+q*.33,x,.025,.5-.4*k);rv.add(b+q*.33,x,.05)

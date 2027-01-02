def r_(a,b,v,f,an=.3,ab=.3):
    d=b-a;t=T(d);fx.add(a,nz(d,f)*(.65+.35*np.sin(2*np.pi*.4*t))*np.clip(t/an,0,1)*np.clip((d-t)/ab,0,1),v)
r_(0,FI['eins'],.09,[200,2500]);r_(FI['zwei'],TG['zweibang']-.05,.05,[80,500])
B0=TG['zweibang'];r_(B0+.15,FI['vier'],.12,[200,3000],.1);r_(FI['vier'],PH,.08,[150,2000])
for b,v in((B0+.02,.34),(TG['viereng']+.35,.18)):fx.add(b,donner(),v);rv.add(b,donner(),v*.3)
t=T(.7);fx.add(B0+.25,nz(.7,[1200,7000])*np.exp(-t*4),.16)
# Alarm
for k in range(3):
    b=TG['viereng']+.55+k*.42;t=T(.26);fx.add(b,np.sign(np.sin(2*np.pi*(820 if k%2 else 640)*t))*.5*np.clip((.26-t)*20,0,1),.035)
# Reifen auf der Piste
b=TG['landdown']+.05;t=T(.5);fx.add(b,np.sin(2*np.pi*(1500-500*t)*t)*nz(.5,[600,5000])*np.exp(-t*6),.2);fx.add(b,donner(),.14)
# Applaus
a=TG['lebalive']+.35
for k in range(70):x=nz(.03,[900,5500])*np.exp(-T(.03)*120);b=a+R.random()*1.8 if 'R' in globals() else a+(k*.618%1)*1.8;fx.add(b,x,.045,(k*.37%1)-.5)

def r_(a,b,v,f,an=.3,ab=.3):
    d=b-a;t=T(d);fx.add(a,nz(d,f)*(.65+.35*np.sin(2*np.pi*.5*t))*np.clip(t/an,0,1)*np.clip((d-t)/ab,0,1),v)
r_(0,FI['eins'],.05,[100,1600]);r_(FI['eins'],FI['zwei'],.03,[300,2500])
# Bohrer
a=TG['zweiin']+.3;d=TG['zweithr']-a+.3;t=T(d);fx.add(a,nz(d,[90,900])*(.5+.5*np.sign(np.sin(2*np.pi*13*t)))*np.clip(t/.2,0,1)*np.clip((d-t)*8,0,1),.06)
fx.add(TG['zweithr']+.35,donner(),.2)
r_(TG['zweithr']+.2,FI['vier'],.06,[150,2600]);r_(FI['vier'],PH,.055,[90,1800])
for b in(TG['vierrig']+.2,TG['viertrees']+.25):fx.add(b,donner(),.16)
# Lift
a=GO;d=TG['liftalive']-a;t=T(d);fx.add(a,np.sin(2*np.pi*(90+45*t/d)*t)*(.6+.4*np.sin(2*np.pi*9*t))*np.clip(t/.2,0,1)*np.clip((d-t)*5,0,1),.05)
b=TG['liftalive']-.05;x=T(1.0);fx.add(b,sum(np.sin(2*np.pi*f*x) for f in(1318,1760))*np.exp(-x*5),.05)
# Plopp der Kaehne
for k in range(9):
    d=.13;t=T(d);x=np.sin(2*np.pi*(240+60*(k%4))*t*(1+5*t))*np.sin(np.pi*t/d);b=TG['barpop']+.05+k*.13;fx.add(b,x,.2,(k%3-1)*.4);rv.add(b,x,.08)

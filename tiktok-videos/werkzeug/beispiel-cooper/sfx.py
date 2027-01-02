def r_(a,b,v,f,an=.5,ab=.4):
    d=b-a;t=T(d);fx.add(a,nz(d,f)*(.65+.35*np.sin(2*np.pi*.23*t))*np.clip(t/an,0,1)*np.clip((d-t)/ab,0,1),v)
r_(0,FI['eins'],.07,[120,900]);r_(FI['zwei'],FI['drei'],.04,[100,600]);r_(FI['vier'],PH,.08,[120,1500])
a=TG['vierstairs']-.1;d=PH-a;fx.add(a,nz(d,[300,4500])*np.clip(T(d)/.6,0,1)*np.clip((d-T(d))*12,0,1),.15)
for b,v in((TG['vierstorm']+.45,.24),(GO-.1,.16)):fx.add(b,donner(),v);rv.add(b,donner(),v*.3)
# Hubschrauber bei der Suche
a=FI['such'];d=FI['bub']-a-.2;t=T(d);fx.add(a,nz(d,[60,700])*np.maximum(0,np.sin(2*np.pi*11*t))**3*np.clip(t/.3,0,1)*np.clip((d-t)*3,0,1),.16)
# Fluss
r_(FI['bub'],FI['ende'],.05,[500,4000])
# Graben
for k in range(4):b=TG['bubboy']+.25+k*.28;fx.add(b,nz(.16,[700,4000])*np.exp(-T(.16)*18),.14)

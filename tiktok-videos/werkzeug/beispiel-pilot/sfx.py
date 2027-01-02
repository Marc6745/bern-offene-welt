fx.add(TG['knallbang']+.36,donner(),.36);rv.add(TG['knallbang']+.36,donner(),.12)
def wind(a,b,v,f=(200,2200)):
    d=b-a;t=T(d);fx.add(a,nz(d,list(f))*(.8+.2*np.sin(2*np.pi*.7*t))*np.clip(t/.3,0,1)*np.clip((d-t)*5,0,1),v)
wind(0,TG['hooklived'],.12)
wind(FI['plane']-.2,TG['knallbang']-.1,.035,(80,500))
wind(TG['knallbang']+.36,PH,.15)
wind(GO-.05,FI['land']-.2,.085)
wind(FI['land']-.2,TG['landland'],.06)

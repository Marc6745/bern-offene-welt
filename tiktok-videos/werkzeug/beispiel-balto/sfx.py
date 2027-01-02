def wind(a,b,v,f=(250,2200)):
    d=b-a;t=T(d);fx.add(a,nz(d,list(f))*(.6+.4*np.sin(2*np.pi*.41*t))*np.clip(t/.5,0,1)*np.clip((d-t)*3,0,1),v)
wind(0,FI['start']-.2,.06);wind(FI['start']-.2,FI['staffel'],.02);wind(FI['staffel']-.2,PH,.05);wind(GO,FI['ende'],.06)
def bell(b,f0=430,v=.1,p=0):
    t=T(.15);f=f0*(1+.5*np.sin(np.pi*t/.15));x=np.sign(np.sin(2*np.pi*np.cumsum(f)/S))+nz(.15,[500,3000])*.8;x=filt(x,[350,2600],'band')*np.sin(np.pi*t/.15)**.7;fx.add(b,x,v,p);rv.add(b,x,v*.5)
for b in(TG['hookdogs']-.1,TG['hookdogs']+.15,TG['staffelsled']-.5,TG['staffelsled']+.5,TG['baltobalto']+.45,TG['baltobalto']+.7,TG['endesaved']+.5,TG['endesaved']+.75):bell(b,430 if int(b*10)%2 else 370,.07,.3)
b=TG['togocrack']-.1
for k in range(5):
    t=T(.25);fx.add(b+k*.21,nz(.25,[400,5000])*np.exp(-t*26),.13,(-1)**k*.5);rv.add(b+k*.21,nz(.25,[400,5000])*np.exp(-t*26),.1)

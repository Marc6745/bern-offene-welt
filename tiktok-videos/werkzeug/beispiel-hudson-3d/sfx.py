def rausch(a,b,v,f,an=.5,ab=.5):
    d=b-a;t=T(d);fx.add(a,nz(d,f)*np.clip(t/an,0,1)*np.clip((d-t)/ab,0,1),v)
def jet(a,b,v):
    d=b-a;t=T(d);x=nz(d,[120,1500])*.8+sum(np.sin(2*np.pi*f*t)*.12 for f in(620,931,1244));fx.add(a,x*np.clip(t/.4,0,1)*np.clip((d-t)/.25,0,1),v)
rausch(0,FI['start']-.2,.05,[200,1600]);jet(FI['start']-.2,TG['vogeleng']+.45,.06)
for k in(0,.28):fx.add(TG['vogeleng']+.45+k,donner(),.28);rv.add(TG['vogeleng']+.45+k,donner(),.1)
t=T(2.4);f=800*np.exp(-t*1.1)+50;fx.add(TG['vogeleng']+.6,np.sin(2*np.pi*np.cumsum(f)/S)*np.exp(-t*.9),.05)
rausch(TG['vogeldead'],PH,.045,[250,2000],.6,.2)
fx.add(GO+.02,donner(),.3);rausch(GO,GO+2.6,.16,[300,7000],.04,2.2);rausch(GO+1,FI['frage']+1,.03,[200,1400],1,1)
# Gaense
for k in range(5):
    b=TG['vogelbirds']-.55+k*.27;t=T(.16);f=520+190*np.sin(np.pi*t/.16);x=np.sign(np.sin(2*np.pi*np.cumsum(f)/S));x=filt(x,[500,2600],'band')*np.sin(np.pi*t/.16);fx.add(b,x,.04,.6-.3*k);rv.add(b,x,.05)
# Schiffshorn
t=T(1.3);x=sum(np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t) for f in(147,185))*np.clip(t/.1,0,1)*np.clip((1.3-t)/.3,0,1);fx.add(TG['rettungboats']-.5,x,.022);rv.add(TG['rettungboats']-.5,x,.04)

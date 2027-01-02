def runter(b,v,f0=700,d=1.0):
    t=T(d);f=f0*np.exp(-t*2.6)+50;x=np.sign(np.sin(2*np.pi*np.cumsum(f)/S))*np.exp(-t*2.2);x=filt(x,1800);fx.add(b,x,v);rv.add(b,x,v*.5)
runter(TG['nullfreeze']-.1,.07);runter(TG['neunn99']+.1,.07,500,1.3)
def plopp(b,f0,v=.07,p=0):
    t=T(.09);x=np.sin(2*np.pi*(f0*t+f0*6*t*t))*np.sin(np.pi*t/.09);fx.add(b,x,v,p);rv.add(b,x,v*.5)
for k in range(5):plopp(.25+k*.16,380+k*70,.07,-.6+.3*k)
for k in range(7):plopp(TG['testjump']-1.0+k*.28,300+(k%2)*110,.06)
# Tuer knarrt
t=T(1.3);f=180+90*t+20*np.sin(2*np.pi*7*t);x=filt(np.sign(np.sin(2*np.pi*np.cumsum(f)/S))*(np.sin(2*np.pi*19*t)>0),[300,2500],'band')*np.sin(np.pi*t/1.3);fx.add(TG['tuerdoor']-.3,x,.05);rv.add(TG['tuerdoor']-.3,x,.1)
# Strom brummt
a=GO-.05;d=TG['neunn99']-a;t=T(d);x=sum(np.sign(np.sin(2*np.pi*f*t)) for f in(100,100.7,200.9));fx.add(a,filt(x,900)*(.7+.3*np.sin(2*np.pi*6*t))*np.clip(t/.3,0,1)*np.clip((d-t)*2,0,1),.018)
fx.add(TG['ich2am']-.05,donner(),.2);rv.add(TG['ich2am']-.05,donner(),.1)

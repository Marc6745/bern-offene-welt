def r_(a,b,v,f,an=.5,ab=.4):
    d=b-a;t=T(d);fx.add(a,nz(d,f)*(.6+.4*np.sin(2*np.pi*.21*t))*np.clip(t/an,0,1)*np.clip((d-t)/ab,0,1),v)
r_(0,PH,.045,[120,1200]);r_(GO,J['end'],.045,[120,1200])
# Holz knarrt
def knarr(b,v=.07,f=130):
    d=.7;t=T(d);ph=np.cumsum(f*(1+.35*np.sin(2*np.pi*.9*t))+6*np.sin(2*np.pi*17*t))/S;x=(2*(ph%1)-1)*(.5+.5*np.sign(np.sin(2*np.pi*(22+9*t)*t)));x=filt(x,1400)*np.sin(np.pi*t/d);fx.add(b,x,v);rv.add(b,x,v*1.2)
for b,f in((TG['hookwheel']+.5,120),(TG['einsright']+.3,95),(TG['zweileer']+.35,140),(TG['zweidark']+.3,105),(TG['dreifight']+.3,125),(TG['vierlog']+.5,90)):knarr(b,.06,f)
# Schiffsglocke aus dem Nebel
def glocke(b,v=.05,f0=740):
    t=T(2.4);x=sum(np.sin(2*np.pi*f*t)*np.exp(-t*k) for f,k in((f0,1.5),(f0*2.02,2.6),(f0*2.8,4)));fx.add(b,x,v);rv.add(b,x,v*1.5)
glocke(.15,.05);glocke(FI['eins']-.15,.04);glocke(TG['einsans']+.45,.045,620);glocke(FI['frage']-.1,.04)
# Tropfen
for k in range(7):
    b=TG['zweidark']+.2+k*.33;d=.07;t=T(d);x=np.sin(2*np.pi*(900+300*(k%3))*t*(1+4*t))*np.sin(np.pi*t/d);fx.add(b,x,.05,(k%3-1)*.5);rv.add(b,x,.08)
fx.add(TG['theoboom']+.35,donner(),.3);rv.add(TG['theoboom']+.35,donner(),.1)
# Seil reisst
b=TG['losrope']+.3;fx.add(b,nz(.25,[1500,9000])*np.exp(-T(.25)*26),.3);x=T(.5);fx.add(b,np.sin(2*np.pi*(300*x-180*x*x))*np.exp(-x*8),.14)

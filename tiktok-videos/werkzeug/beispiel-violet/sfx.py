def r_(a,b,v,f,an=.5,ab=.4):
    d=b-a;t=T(d);fx.add(a,nz(d,f)*(.65+.35*np.sin(2*np.pi*.23*t))*np.clip(t/an,0,1)*np.clip((d-t)/ab,0,1),v)
r_(0,PH,.04,[150,1400]);r_(FI['kopf'],J['end'],.035,[150,1400])
def horn(b,v=.03,d=1.5):
    t=T(d);x=sum(np.sin(2*np.pi*f*t)+.45*np.sin(4*np.pi*f*t)+.2*np.sin(6*np.pi*f*t) for f in(98,123.5))*np.clip(t/.12,0,1)*np.clip((d-t)/.35,0,1);fx.add(b,x,v);rv.add(b,x,v*1.4)
horn(FI['eins']-.1);horn(TG['endework']+.5)
for b,v in((TG['einswar']+.55,.26),(TG['zweiberg']+.45,.2),(TG['dreiboom']+.55,.34)):fx.add(b,donner(),v);rv.add(b,donner(),v*.3)
# Schiffsglocke
def glocke(b,v=.05):
    t=T(1.6);x=sum(np.sin(2*np.pi*f*t)*np.exp(-t*k) for f,k in((1180,2.2),(2360,3.6),(3190,5)));fx.add(b,x,v);rv.add(b,x,v)
for k in(0,.3,.6):glocke(TG['zweiberg']-.75+k,.03)
# Propeller
a=TG['propprop']-1.0;d=PH-a;t=T(d);fx.add(a,nz(d,[50,500])*(.5+.5*np.sign(np.sin(2*np.pi*5.5*t)))*np.clip(t/.8,0,1)*np.clip((d-t)*8,0,1),.16)
fx.add(PH-.15,nz(.9,[300,5000])*np.exp(-T(.9)*5),.14)
def blase(f0,d=.09):
    t=T(d);return np.sin(2*np.pi*(f0*t+f0*5*t*t))*np.sin(np.pi*t/d)
RB=np.random.default_rng(3)
for k in range(9):x=blase(260+RB.random()*400);b=GO-.2+k*.22;fx.add(b,x,.09,RB.random()-.5);rv.add(b,x,.08)

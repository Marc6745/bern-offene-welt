for b,v in((TG['wellewave']-.1,.8),(TG['welleflip'],.7)):fx.add(b,donner(),v*.42);rv.add(b,donner(),v*.12)
# Meer am Anfang, Sturm, dann Unterwasser-Dröhnen und Blasen
a=FI['koch']-.3;d=PH-a;t=T(d);fx.add(a,nz(d,[150,1400])*.16*(.6+.4*np.sin(2*np.pi*.23*t))*np.clip(t/.8,0,1)*np.clip((d-t)*4,0,1),1)
a=GO-.1;d=FI['ende']-a;t=T(d);fx.add(a,nz(d,[40,170])*.22*np.clip(t/1,0,1)*np.clip((d-t)/1,0,1),1)
RB=np.random.default_rng(3)
def blase(f0,d=.09):
    t=T(d);return np.sin(2*np.pi*(f0*t+f0*5*t*t))*np.sin(np.pi*t/d)
for k in range(int((FI['ende']-GO)/.55)):
    b=GO+k*.55+RB.random()*.4
    for q in range(RB.integers(1,4)):x=blase(260+RB.random()*420);fx.add(b+q*.07,x,.10,RB.random()*1.4-.7);rv.add(b+q*.07,x,.08)
for k in range(5):  # Metall aechzt
    b=GO+2+k*3.9
    if b<FI['hand']:
        t=T(1.5);f=95+25*np.sin(2*np.pi*1.3*t);x=filt(np.sign(np.sin(2*np.pi*np.cumsum(f)/S)),[180,900],'band')*np.sin(np.pi*t/1.5)**2;fx.add(b,x,.05);rv.add(b,x,.12)

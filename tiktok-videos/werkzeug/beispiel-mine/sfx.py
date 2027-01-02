def grollen(a,d,v):
    t=T(d);x=nz(d,[40,420])*(.6+.4*np.sin(2*np.pi*3.1*t))*np.clip(t/.4,0,1)*np.clip((d-t)/.6,0,1);fx.add(a,x,v)
RB=np.random.default_rng(3)
def steine(a,d,v,n_):
    for k in range(n_):
        t=T(.16);f=300+RB.random()*900;fx.add(a+RB.random()*d,nz(.16,[f,f*3])*np.exp(-t*38),v*(.4+RB.random()),RB.random()*1.4-.7)
grollen(TG['hooktrap']-.1,1.5,.2);steine(TG['hooktrap'],1.2,.16,14)
grollen(TG['minerock']-.1,PH-TG['minerock'],.11);steine(TG['minerock'],PH-TG['minerock']-.3,.07,26)
fx.add(TG['minecol']+.4,donner(),.3)
# Tropfen in der Hoehle
for k in range(int((FI['such']-GO)/1.35)):
    t=T(.25);f0=1300+RB.random()*500;x=np.sin(2*np.pi*(f0*t+1500*t*t))*np.exp(-t*26);b=GO+.5+k*1.35;fx.add(b,x,.06,RB.random()-.5);rv.add(b,x,.14)
# Bohrer
a=FI['such']-.2;d=TG['zettelsev']-a;t=T(d);fx.add(a,(nz(d,[180,1400])*(np.sin(2*np.pi*13*t)>0)*.6+nz(d,[60,260])*.6)*np.clip(t/.5,0,1)*np.clip((d-t)/.4,0,1),.065)
# Seilwinde
a=FI['raus']-.2;d=FI['ende']-a;t=T(d);fx.add(a,nz(d,[300,900])*(.6+.4*np.sin(2*np.pi*6*t))*np.clip(t/.5,0,1)*np.clip((d-t)/.5,0,1),.04)

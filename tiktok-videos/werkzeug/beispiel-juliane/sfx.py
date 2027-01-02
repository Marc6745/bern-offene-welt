for b,v in((TG['stormstorm']-.5,.35),(TG['stormbolt']-.05,.9),(TG['stormbreak'],.8)):fx.add(b,donner(),v*.42);rv.add(b,donner(),v*.12)
a=FI['storm']-.4;d=FI['fall']+.3-a;t=T(d);fx.add(a,nz(d,[1500,9000])*.045*np.clip(t/.5,0,1)*np.clip((d-t)/.8,0,1),1)
a=FI['fall']-.3;d=PH-a;t=T(d);w=nz(d,[200,2200])*(.45+.55*t/d)*(1+.25*np.sin(2*np.pi*.9*t))*np.clip(t/.3,0,1)*np.clip((d-t)*12,0,1);fx.add(a,w,.17)
a=0;d=TG['hooklived'];t=T(d);fx.add(0,nz(d,[200,1800])*.13*np.clip((d-t)*3,0,1),1)
# Dschungel: Grillen, Voegel, Wasser
a=GO-.1;d=FI['end']-a;t=T(d);env_=np.clip(t/1.2,0,1)*np.clip((d-t)/1,0,1);fx.add(a,np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*21*t)>.2)*(.5+.5*np.sin(2*np.pi*.7*t))*.016*env_,1,.5);fx.add(a,nz(d,[3000,7000])*.012*env_,1,-.4)
RB=np.random.default_rng(8)
for k in range(int(d/1.1)):
    b=a+.5+k*1.1+RB.random()*.7;f0=1700+RB.random()*1500;n_=RB.integers(2,5);p=RB.random()*1.6-.8
    for q in range(n_):
        t=T(.11);x=np.sin(2*np.pi*(f0*t+2600*t*t*(1 if k%2 else -1)))*np.sin(np.pi*t/.11);fx.add(b+q*.15,x,.09,p);rv.add(b+q*.15,x,.06)
a=FI['rule'];d=FI['end']-a;t=T(d);fx.add(a,nz(d,[500,3500])*.028*(1+.3*np.sin(2*np.pi*.5*t))*np.clip(t/1,0,1)*np.clip((d-t)/1,0,1),1)

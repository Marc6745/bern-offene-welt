def turb(a,b,v,f0=1):
    d=b-a;t=T(d);fx.add(a,nz(d,[70,700])*np.clip(t/.3,0,1)*np.clip((d-t)*3,0,1),v)
def aus(a):
    t=T(1.6);f=900*np.exp(-t*1.6)+60;fx.add(a,np.sin(2*np.pi*np.cumsum(f)/S)*np.exp(-t*1.3)*np.clip(t*40,0,1),.05);rv.add(a,np.sin(2*np.pi*np.cumsum(f)/S)*np.exp(-t*1.3),.05)
turb(0,TG['hookdead'],.06);aus(TG['hookdead']+.3)
turb(FI['flug']-.2,TG['fluge1'],.06);turb(TG['fluge1'],TG['fluge2'],.035);aus(TG['fluge1']);aus(TG['fluge2'])
# Alarm
for k in range(4):
    t=T(.13);fx.add(TG['flugalarm']+.3+k*.24,np.sign(np.sin(2*np.pi*1050*t))*np.clip((.13-t)*60,0,1)*np.clip(t*200,0,1),.022)
# Wind im Gleitflug
a=GO-.05;d=TG['landwheel']-a;t=T(d);fx.add(a,nz(d,[300,1800])*(.6+.4*np.sin(2*np.pi*.3*t))*np.clip(t/.6,0,1)*np.clip((d-t)*3,0,1),.035)
# Kratzen auf der Piste
a=TG['landwheel']+.45;d=TG['landstop']-a;t=T(d);fx.add(a,nz(d,[900,7000])*(.5+.5*np.sign(np.sin(2*np.pi*23*t)))*np.clip(t/.05,0,1)*np.clip((d-t)/.9,0,1),.06)
fx.add(a,donner(),.2)

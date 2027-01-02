def r_(a,b,v,f,an=.3,ab=.3):
    d=b-a;t=T(d);fx.add(a,nz(d,f)*(.65+.35*np.sin(2*np.pi*.5*t))*np.clip(t/an,0,1)*np.clip((d-t)/ab,0,1),v)
r_(0,FI['eins'],.06,[90,1400])
a=TG['zweiin']+.3;d=TG['zweithr']-a+.3;t=T(d);fx.add(a,nz(d,[90,900])*(.5+.5*np.sign(np.sin(2*np.pi*14*t)))*np.clip(t/.2,0,1)*np.clip((d-t)*8,0,1),.07)
for b,v in((TG['zweithr']+.8,.26),(TG['dreiwhirl']+1.2,.14),(TG['vierrig']+.85,.2),(TG['viertrees']+.6,.14),(GO,.2)):fx.add(b,donner(),v);rv.add(b,donner(),v*.3)
r_(TG['zweithr']+.2,FI['fisch'],.06,[150,2600]);r_(FI['fisch'],PH,.055,[90,1800])
# Alarm im Bergwerk
def alarm(a,b,v=.03):
    k=0
    while a+k*.5<b:
        t=T(.42);f=620+260*t/.42;fx.add(a+k*.5,np.tanh(2.5*np.sin(2*np.pi*f*t))*np.clip(t*40,0,1)*np.clip((.42-t)*20,0,1),v);rv.add(a+k*.5,np.sin(2*np.pi*f*t),v*.7);k+=1
alarm(TG['zweithr']+.9,TG['dreiflick']+.5,.022);alarm(TG['vierrise']-1.0,PH-1.6,.026);alarm(GO+.1,TG['liftalive']-.9,.018)
# Bootsmotor
a=FI['fisch'];d=TG['fischland']+.2-a;t=T(d);fx.add(a,np.tanh(3*np.sin(2*np.pi*(62*t+9*t*t/d)))*(.7+.3*np.sin(2*np.pi*23*t))*np.clip(t/.3,0,1)*np.clip((d-t)*3,0,1),.05)
# Herzschlag vor der Stille, Lift
a=GO;d=TG['liftalive']-a;t=T(d);fx.add(a,np.sin(2*np.pi*(90+50*t/d)*t)*(.6+.4*np.sin(2*np.pi*9*t))*np.clip(t/.2,0,1)*np.clip((d-t)*5,0,1),.045);r_(GO,TG['liftalive'],.045,[120,1500])
b=TG['liftalive']-.05;x=T(1.0);fx.add(b,sum(np.sin(2*np.pi*f*x) for f in(1318,1760))*np.exp(-x*5),.05)
for k in range(9):
    d=.13;t=T(d);x=np.sin(2*np.pi*(240+60*(k%4))*t*(1+5*t))*np.sin(np.pi*t/d);b=TG['barpop']+.05+k*.13;fx.add(b,x,.2,(k%3-1)*.4);rv.add(b,x,.08)

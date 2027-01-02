fx.add(TG['hookex']+.5,donner(),.4);rv.add(TG['hookex']+.5,donner(),.2)
fx.add(TG['knallup']+.35,donner(),.4);rv.add(TG['knallup']+.35,donner(),.2)
def rausch(a,b,v,f,an=.5,ab=.5):
    d=b-a;t=T(d);fx.add(a,nz(d,f)*np.clip(t/an,0,1)*np.clip((d-t)/ab,0,1),v)
rausch(FI['start']-.3,TG['startmoon']-.2,.13,[40,600],.3,.9)
rausch(TG['knallup']+.5,FI['boot'],.025,[1500,7000],.1,1.5)
rausch(TG['heimearth'],PH,.13,[60,1200],1.8,.15)
rausch(GO,FI['frage'],.03,[200,1600],.6,.8)
# Funkpiepen
for b in(FI['boot']-.1,FI['mond']+2.2,FI['filter']-.1,TG['heimradio']+.5):
    t=T(.22);x=np.sin(2*np.pi*2475*t)*np.clip(t*200,0,1)*np.clip((.22-t)*200,0,1);fx.add(b,x,.022);rv.add(b,x,.02)

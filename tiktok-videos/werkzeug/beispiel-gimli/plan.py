# Musik «Rock-Jagd»: a-Moll, 152 Schlaege, E-Gitarren, Schlagzeug, Blechblaeser
BEAT=60/152
AKK={'Am':(33,[57,60,64]),'F':(41,[57,60,65]),'G':(31,[55,59,62]),'C':(36,[55,60,64]),'E':(40,[56,59,64]),'Dm':(38,[57,62,65])}
R1=['Am','Am','F','E'];R2=['Am','F','Dm','E'];R3=['F','G','Am','C']
ARP=[0,0,1,0,2,0,1,2];ARPART='rechteck'
BASSR=[(i*.5,.4) for i in range(8)]
MOTIV=[[(0,3,.5),(.5,3,.5),(1.5,4,.5),(2,5,1.5)],[(0,4,1),(1,3,1),(2,2,2)],[(0,3,.5),(.5,4,.5),(1,5,1),(2,6,2)],[(0,5,1.5),(1.5,4,.5),(2,4,2)]]
DRUM={1:([0,2],[],8),2:([0,2.5],[1,3],8),3:([0,.5,2,2.5],[1,3],16)}
SOLO=30;SOLO2=61;FLAE=48;ZUPF=28;ENDE=(33,45,52)
MIXX={'solo':(30,.55,.3),'solo2':(61,.55,.45),'zupf':(28,.75,.2),'flae':(48,.45,.5)}
SEC=[(0.0,R1,'xzupf xbass xdr3 xmot xbraam'),
(t_('hookdead')-.45,R1,'xorg xflae herz'),
(FI['flug']-.3,R1,'xzupf xbass xdr1'),
(t_('flugalarm')-.05,R2,'xzupf xbass xdr2 xflae'),
(t_('fluge2')-.05,R2,'xzupf xbass xdr3 xmot xbraam'),
(GO,R1,'xflae tick xarp1'),
(FI['gleit']-.3,R2,'xzupf xbass tick xflae'),
(t_('gleithobby')-.1,R3,'xzupf xbass xdr2 xflae'),
(FI['ziel']-.3,R2,'xzupf xbass xdr2 tick'),
(t_('zielbase')-.1,R3,'xzupf xbass xdr3 xmot xflae'),
(FI['rennen']-.3,R1,'xzupf xbass xdr1 xarp1'),
(t_('rennenfam')-.05,R2,'xzupf xbass xdr3 xmot xbraam'),
(FI['land']-.3,R1,'xflae tick xorg herz'),
(t_('landwheel')-.05,R2,'xzupf xbass xdr3 xmot xmot2 xbraam toms3'),
(t_('landstop')+.1,R1,'xflae herz'),
(FI['ende']-.3,R1,'xflae xarp1 tick'),
(t_('endealive')-.05,R3,'xzupf xbass xdr3 xmot2 xmot xflae xbraam'),
(FI['frage']-.25,R1,'xzupf xbass xdr3 xmot'),
(J['end']+.15,None,'')]
ANSTIEG=[(t_('hookdead')-.45,1.1,.24),(PH-.03,1.1,.38),(t_('rennenfam')-.05,1.0,.26),(t_('landwheel')-.05,1.5,.36),(t_('endealive')-.05,1.2,.32),(FI['frage']-.25,.8,.25)]
LEISE=[(t_('landwheel'),LN['land'][0]['e'],.7)]

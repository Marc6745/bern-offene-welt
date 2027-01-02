# Musik «Marimba-Puls»: g-Moll, 126 Schlaege, Marimba-Muster, gerader Bass-Schlag, tiefe Streicher, Klarinette
BEAT=60/126
AKK={'Gm':(31,[58,62,67]),'Eb':(39,[58,63,67]),'Cm':(36,[60,63,67]),'D':(38,[57,62,66]),'Bb':(34,[58,62,65]),'F':(41,[57,60,65])}
M1=['Gm','Gm','Eb','D'];M2=['Gm','Eb','Cm','D'];M3=['Eb','F','Gm','Bb']
ARP=[0,2,1,3,2,4,1,3];ARPART='glas'
BASSR=[(.5,.4),(1.5,.4),(2.5,.4),(3.5,.4)]
MOTIV=[[(0,3,1.5),(1.5,4,.5),(2,2,2)],[(0,1,1),(1,2,1),(2,3,2)],[(0,2,1.5),(1.5,1,.5),(2,0,2)],[(0,1,3),(3,2,1)]]
DRUM={1:([0,2],[],0),2:([0,1,2,3],[],8),3:([0,1,2,3],[1,3],16)}
SOLO=71;SOLO2=48;FLAE=49;ZUPF=12;ENDE=(31,43,55)
MIXX={'zupf':(12,1.0,.4),'solo':(71,.55,.5),'solo2':(48,.6,.5),'flae':(49,.5,.55)}
SEC=[(0.0,M1,'xzupf xbass xdr2 xbraam'),
(FI['start']-.3,M1,'xzupf xdr1 xflae'),
(t_('startin')-.1,M1,'xzupf xbass xdr1 xflae xmot'),
(FI['regen']-.3,M2,'xzupf xbass xdr2 xflae'),
(t_('regenrain')+.5,M2,'xzupf xbass xdr2 xmot xbraam'),
(GO,M1,'xflae herz xarp1'),
(t_('tagenine')+.6,M2,'xzupf herz xflae tick'),
(t_('tagedivers')-.2,M2,'xzupf xbass xdr2 xmot'),
(FI['fund']-.3,M1,'xzupf xdr1 xflae tick'),
(t_('fundall')-.05,M3,'xzupf xbass xdr3 xmot2 xflae xbraam'),
(FI['weit']-.3,M2,'xzupf xbass xdr1 xflae'),
(t_('weitunder')-.1,M2,'xzupf xbass xdr2 xmot xbraam'),
(FI['plan']-.3,M2,'xzupf xbass xdr2 xflae'),
(t_('plancarry')-.1,M2,'xzupf xbass xdr3 xmot xflae'),
(FI['held']-.35,M1,'xflae xarp1'),
(FI['raus']-.3,M2,'xzupf xbass xdr2 xflae'),
(t_('rausfree')-.1,M3,'xzupf xbass xdr3 xmot2 xmot xflae xbraam'),
(FI['frage']-.25,M1,'xzupf xbass xdr2 xmot'),
(J['end']+.15,None,'')]
ANSTIEG=[(t_('regenrain')+.5,1.3,.28),(PH-.03,1.2,.38),(t_('fundall')-.05,1.2,.3),(t_('rausfree')-.1,1.4,.34),(FI['frage']-.25,.8,.22)]
LEISE=[(t_('regenrain')+.5,LN['regen'][0]['e'],.6)]

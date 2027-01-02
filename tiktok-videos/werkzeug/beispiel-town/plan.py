# Musik «Raetsel-Stadt»: d-Moll, Trap-Beat (150, halbes Tempo), Spieldose, Zupfstreicher, tiefer Bass
BEAT=60/150
AKK={'Dm1':(38,[57,62,65]),'Bb1':(34,[58,62,65]),'Gm1':(31,[58,62,67]),'A1':(33,[57,61,64]),'F1':(41,[57,60,65]),'C1':(36,[55,60,64])}
P1=['Dm1','Dm1','Bb1','A1'];P2=['Dm1','Bb1','Gm1','A1'];P3=['Bb1','C1','Dm1','F1']
ARP=[0,-1,1,2,-1,1,3,2];ARP=[0,2,1,2,3,2,1,2];ARPART='glas'
BASSR=[(0,1.6),(2.5,.9)]
MOTIV=[[(0,3,.5),(.5,4,.5),(1,5,1),(2.5,4,.5),(3,3,1)],[(0,2,1),(1.5,3,.5),(2,1,2)],[(0,3,.5),(.5,4,.5),(1,5,1),(2.5,6,.5),(3,5,1)],[(0,4,1.5),(1.5,3,.5),(2,2,2)]]
DRUM={1:([0,2.5],[],8),2:([0,2.5],[2],16),3:([0,.75,2.5,3.5],[2],16)}
SOLO=10;SOLO2=11;FLAE=48;ZUPF=45;ENDE=(26,38,50)
MIXX={'solo':(10,.9,.5),'solo2':(11,.6,.5),'zupf':(45,.85,.35),'flae':(48,.42,.5)}
SEC=[(0.0,P1,'xzupf xbass xdr2 xmot'),
(FI['null']-.3,P1,'xzupf xdr1 xmot'),
(t_('nullfreeze')-.1,P1,'xorg xarp1'),
(FI['regel']-.3,P2,'xzupf xbass xdr2 xmot'),
(FI['ich']-.3,P1,'xzupf tick xarp1'),
(t_('ichhundred')-.1,P3,'xzupf xbass xdr3 xmot xmot2'),
(FI['mom']-.3,P2,'xzupf xbass xdr2 xflae'),
(t_('mombase')-.9,P1,'xflae herz xarp1'),
(FI['tuer']-.3,P1,'xzupf tick xorg herz'),
(GO,P1,'xflae xorg xarp1'),
(t_('kabelcable')-.05,P2,'xzupf xbass xdr2 xflae xmot'),
(t_('kabelbed')-.1,P1,'xorg xflae herz'),
(FI['ich2']-.3,P2,'xzupf xbass xdr2 xflae'),
(t_('ich2am')-.05,P3,'xzupf xbass xdr3 xmot xmot2 xflae xbraam'),
(FI['neun']-.3,P1,'xarp1 xflae herz'),
(FI['frage']-.3,P2,'xzupf xbass xdr3 xmot'),
(J['end']+.15,None,'')]
ANSTIEG=[(t_('ichhundred')-.1,.7,.16),(PH-.03,1.5,.32),(t_('kabelbed')-.1,1.0,.2),(t_('ich2am')-.05,1.0,.26)]
LEISE=[]

# Musik «Gipfel-Jagd»: cis-Moll, 148 Schlaege, 3+3+2-Trommeln, Hackbrett, Geige
BEAT=60/148
AKK={'Cm#':(37,[56,61,64]),'A':(33,[57,61,64]),'F#m':(30,[57,61,66]),'G#':(32,[56,60,63]),'E':(40,[56,59,64]),'B':(35,[59,63,66])}
B1=['Cm#','Cm#','A','G#'];B2=['Cm#','A','F#m','G#'];B3=['A','B','Cm#','E']
ARP=[0,2,3,0,2,3,1,2];ARPART='saege'
BASSR=[(0,1.3),(1.5,1.3),(3,.9)]
MOTIV=[[(0,3,.75),(.75,4,.75),(1.5,5,1.5),(3,4,1)],[(0,3,1.5),(1.5,2,1.5),(3,1,1)],[(0,4,.75),(.75,3,.75),(1.5,2,1.5),(3,3,1)],[(0,2,3),(3,4,1)]]
DRUM={1:([0,3],[],8),2:([0,1.5,3],[2],8),3:([0,1.5,3,3.5],[1,2,3.25],16)}
SOLO=40;SOLO2=48;FLAE=49;ZUPF=15;ENDE=(25,37,49)
MIXX={'zupf':(15,.95,.35),'solo':(40,.75,.45),'solo2':(48,.55,.5),'flae':(49,.5,.55)}
SEC=[(0.0,B1,'xzupf xbass xdr3 xmot xbraam'),
(FI['berg']-.3,B1,'xzupf xbass xdr1 xflae'),
(t_('bergtop')-.1,B3,'xzupf xbass xdr2 xmot xflae'),
(FI['unfall']-.3,B2,'xzupf xdr1 xflae tick'),
(t_('unfallsnap')+.3,B2,'xzupf xbass xdr3 xmot xbraam'),
(FI['seil']-.3,B1,'xzupf xbass xdr2 xflae'),
(FI['klippe']-.3,B2,'xzupf xbass xdr2 xmot'),
(t_('klippepull')-.1,B2,'xzupf xbass xdr3 xmot xflae xbraam'),
(FI['wahl']-.3,B1,'xflae herz tick xarp1'),
(GO,B2,'xzupf xorg xflae xbraam toms2'),
(t_('spaltedead')-.1,B1,'xflae herz'),
(FI['kriech']-.3,B2,'xzupf xbass xdr1 xmot'),
(t_('kriechdays')-.1,B2,'xzupf xbass xdr2 xmot xflae'),
(FI['camp']-.3,B1,'xzupf xbass xdr1 xflae tick'),
(t_('camptent')-.1,B3,'xzupf xbass xdr3 xmot xmot2 xflae xbraam'),
(FI['frage']-.25,B1,'xzupf xbass xdr3 xmot'),
(J['end']+.15,None,'')]
ANSTIEG=[(t_('unfallsnap')+.3,1.1,.26),(t_('klippepull')-.1,1.2,.26),(PH-.03,2.0,.38),(t_('camptent')-.1,1.3,.3),(FI['frage']-.25,.8,.22)]
LEISE=[(t_('unfallsnap')+.2,LN['unfall'][0]['e']+.2,.7)]

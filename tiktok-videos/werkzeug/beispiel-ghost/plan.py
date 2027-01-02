# Musik «Geisterschiff»: h-Moll mit tiefem C, 132 Schlaege, Roehrenglocken, Celesta, Geisterpfeife, Chor, pumpender Bass
BEAT=60/132
AKK={'Hm':(35,[59,62,66]),'Cn':(36,[60,64,67]),'Gn':(31,[59,62,67]),'Emn':(40,[59,64,67]),'Fisn':(30,[58,61,66]),'Dn':(38,[57,62,66])}
S1=['Hm','Hm','Cn','Hm'];S2=['Hm','Gn','Emn','Fisn'];S3=['Emn','Cn','Hm','Fisn']
ARP=[0,2,3,2,1,2,4,2];ARPART='glas'
BASSR=[(.5,.35),(1.5,.35),(2.5,.35),(3.5,.35)]
MOTIV=[[(0,3,2),(2,2,2)],[(0,4,3),(3,3,1)],[(0,5,2),(2,4,1),(3,3,1)],[(0,2,4)]]
DRUM={1:([0,2],[],0),2:([0,1,2,3],[2],8),3:([0,1,2,3],[1,3],16)}
SOLO=14;SOLO2=78;FLAE=52;ZUPF=8;ENDE=(35,47,54)
MIXX={'zupf':(8,.65,.4),'solo':(14,.7,.5),'solo2':(78,.28,.5),'flae':(52,.6,.6)}
SEC=[(0.0,S1,'xzupf xbass xdr3 xmot xflae xbraam'),
(FI['eins']-.2,S1,'xzupf xbass xdr2 xmot'),
(t_('einsans')+.35,S1,'xflae xzupf herz'),
(FI['zwei']-.2,S2,'xzupf xbass xdr1 xflae'),
(t_('zweidark')-.1,S2,'xzupf xbass xdr2 xflae tick'),
(FI['drei']-.2,S2,'xzupf xbass xdr2 xmot xmot2'),
(FI['vier']-.2,S3,'xzupf xbass xdr3 xmot xflae toms1'),
(FI['quiet']-.1,S1,'xflae herz tick'),
(GO,S2,'xbass xflae xdr2 xarp1 toms1 xbraam'),
(t_('theogas')-.3,S3,'xbass xflae xdr3 xarp1 toms2'),
(t_('theoboom')+.3,S3,'xzupf xbass xdr3 xmot xflae toms3 xbraam'),
(FI['los']-.2,S2,'xzupf xbass xdr3 xmot2 xflae toms2'),
(t_('losrope')+.3,S3,'xzupf xbass xdr3 xmot xflae xbraam'),
(FI['ende']-.2,S1,'xzupf xflae xbass xdr1'),
(FI['frage']-.2,S1,'xzupf xbass xdr3 xmot xflae'),
(J['end']+.15,None,'')]
ANSTIEG=[(t_('einsans')+.35,1.0,.18),(FI['vier']-.2,1.0,.18),(PH-.03,1.5,.3),(t_('theoboom')+.3,1.4,.3),(t_('losrope')+.3,1.0,.2),(FI['frage']-.2,.8,.2)]
LEISE=[]

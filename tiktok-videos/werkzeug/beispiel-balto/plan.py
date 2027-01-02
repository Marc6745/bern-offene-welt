# Musik «Schlitten-Galopp»: b-Moll, 156 Schlaege, Galopp-Trommeln, Cembalo, Trompete, tiefe Streicher
BEAT=60/156
AKK={'Bbm':(34,[58,61,65]),'Gb':(30,[58,61,66]),'Ebm':(39,[58,63,66]),'F7':(41,[57,60,65]),'Db':(37,[56,61,65]),'Ab':(32,[56,60,63])}
G1=['Bbm','Bbm','Gb','F7'];G2=['Bbm','Gb','Ebm','F7'];G3=['Gb','Ab','Bbm','Db']
ARP=[0,1,2,3,2,1,2,4];ARPART='rechteck'
BASSR=[(0,.45),(.5,.2),(.75,.2),(1,.45),(1.5,.2),(1.75,.2),(2,.45),(2.5,.2),(2.75,.2),(3,.45),(3.5,.2),(3.75,.2)]
MOTIV=[[(0,3,1),(1,4,.5),(1.5,5,.5),(2,4,2)],[(0,3,1.5),(1.5,2,.5),(2,1,2)],[(0,2,1),(1,3,.5),(1.5,4,.5),(2,5,2)],[(0,4,1),(1,3,1),(2,2,2)]]
DRUM={1:([0,2],[],8),2:([0,.75,2,2.75],[1,3],8),3:([0,.5,.75,2,2.5,2.75],[1,1.5,1.75,3,3.5,3.75],8)}
SOLO=56;SOLO2=60;FLAE=48;ZUPF=6;ENDE=(22,34,46)
MIXX={'zupf':(6,.7,.35),'solo':(56,.6,.45),'solo2':(60,.55,.5),'flae':(48,.55,.55)}
SEC=[(0.0,G1,'xzupf xbass xdr3 xmot xbraam'),
(FI['start']-.3,G1,'xzupf xdr1 xflae'),
(t_('startmiles')-1,G2,'xzupf xbass xdr1 xflae'),
(FI['problem']-.3,G2,'xzupf xbass xdr2 xflae'),
(FI['staffel']-.3,G2,'xzupf xbass xdr3 xmot xflae xbraam'),
(FI['kalt']-.3,G1,'xzupf xbass xdr2 xflae'),
(t_('kaltflip')-.1,G2,'xzupf xbass xdr3 xmot'),
(FI['togo']-.3,G2,'xzupf xbass xdr3 xmot xflae'),
(GO,G1,'xflae herz'),
(t_('baltobalto')-.1,G3,'xzupf xbass xdr2 xmot2 xflae xbraam'),
(FI['lauf']-.3,G2,'xzupf xbass xdr3 xmot xflae'),
(FI['ende']-.3,G2,'xzupf xbass xdr2 xflae'),
(t_('endesaved')-.1,G3,'xzupf xbass xdr3 xmot xmot2 xflae xbraam'),
(FI['frage']-.25,G1,'xzupf xbass xdr2 xmot'),
(J['end']+.15,None,'')]
ANSTIEG=[(FI['staffel']-.3,.9,.24),(PH-.03,1.4,.36),(t_('baltobalto')-.1,1.2,.24),(t_('endesaved')-.1,1.3,.3),(FI['frage']-.25,.8,.22)]
LEISE=[]

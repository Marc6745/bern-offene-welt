# Musik «Sumpf-Banjo»: g-Moll-Blues, 160 Schlaege, Banjo, Mundharmonika, gezupfter Bass, Waschbrett, tiefe Streicher
BEAT=60/160
AKK={'Gb7':(31,[58,62,65]),'Cb7':(36,[58,60,63]),'Db7':(38,[57,60,66]),'Ebx':(27,[58,63,67]),'Fxx':(29,[57,60,65]),'Bbx':(34,[58,62,65])}
S1=['Gb7','Gb7','Cb7','Db7'];S2=['Gb7','Fxx','Ebx','Db7'];S3=['Bbx','Fxx','Cb7','Db7']
ARP=[0,2,1,3,0,2,4,1];ARPART='rechteck'
BASSR=[(0,.5),(1,.5),(2,.5),(3,.5)]
MOTIV=[[(0,3,.5),(.5,4,1),(1.5,3,.5),(2,2,2)],[(0,3,.5),(.5,4,.5),(1,5,1),(2,4,.5),(2.5,3,1.5)],[(0,5,1.5),(1.5,4,.5),(2,3,1),(3,2,1)],[(0,1,.5),(.5,2,.5),(1,3,3)]]
DRUM={1:([0,2],[],8),2:([0,2],[1,3],16),3:([0,1.5,2,3.5],[1,3],16)}
SOLO=22;SOLO2=27;FLAE=48;ZUPF=105;ENDE=(31,43,55)
MIXX={'zupf':(105,.55,.15),'solo':(22,.5,.35),'solo2':(27,.5,.4),'flae':(48,.55,.55)}
SEC=[(0.0,S1,'xzupf xbass xdr3 xmot xflae xbraam'),
(FI['eins']-.25,S1,'xzupf xbass xdr2 xmot'),
(FI['zwei']-.25,S2,'xzupf xbass xdr2 xflae'),
(t_('zweiin')+.2,S2,'xflae xbass xdr1 tick'),
(t_('zweithr')+.15,S2,'xzupf xbass xdr3 xflae toms2 xbraam'),
(t_('dreiwhirl')-.1,S2,'xzupf xbass xdr3 xmot xflae toms3 xarp1'),
(t_('viertrees')+.6,S2,'xzupf xbass xdr2 xflae toms1 herz'),
(GO,S2,'xzupf xbass xdr3 xflae tick'),
(t_('liftalive')-.1,S3,'xzupf xbass xdr3 xmot xmot2 xflae xbraam'),
(FI['bar']-.25,S1,'xzupf xbass xdr1'),
(t_('barpop')-.05,S3,'xzupf xbass xdr3 xmot xmot2 xflae'),
(FI['frage']-.25,S1,'xzupf xbass xdr3 xmot'),
(J['end']+.15,None,'')]
ANSTIEG=[(t_('zweithr')+.15,1.4,.26),(t_('dreiwhirl')-.1,1.0,.2),(PH-.03,1.3,.3),(t_('liftalive')-.1,1.2,.24),(FI['frage']-.25,.8,.2)]
LEISE=[]

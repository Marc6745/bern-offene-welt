# Musik «Drum and Bass»: f-Moll, 172 Schlaege, schnelle Breakbeats, dunkler Bass, Streicher, Synth-Stiche
BEAT=60/172
AKK={'Fm':(29,[56,60,65]),'Db':(37,[56,61,65]),'Eb':(39,[55,58,63]),'Bbm':(34,[58,61,65]),'C':(36,[55,60,64]),'Ab':(32,[56,60,63])}
N1=['Fm','Fm','Db','C'];N2=['Fm','Db','Bbm','C'];N3=['Db','Eb','Fm','Ab']
ARP=[0,3,1,4,2,3,1,5];ARPART='rechteck'
BASSR=[(0,1.4),(1.5,.9),(2.75,.4),(3.25,.6)]
MOTIV=[[(0,3,3),(3,2,1)],[(0,4,2),(2,3,2)],[(0,2,3),(3,3,1)],[(0,1,4)]]
DRUM={1:([0],[],16),2:([0,2.5],[1,3],16),3:([0,1.75,2.5],[1,2.25,3,3.75],16)}
SOLO=48;SOLO2=61;FLAE=49;ZUPF=45;ENDE=(29,41,53)
MIXX={'solo':(48,.75,.5),'solo2':(61,.5,.45),'flae':(49,.5,.5),'zupf':(45,.55,.3)}
SEC=[(0.0,N1,'xarp xbass xdr2 xbraam'),
(FI['start']-.3,N1,'xflae xarp1 xdr1 tick'),
(FI['vogel']-.3,N1,'xarp xbass xdr1 xflae'),
(t_('vogeleng')+.45,N2,'xarp xbass xdr3 xmot xbraam'),
(FI['stadt']-.3,N2,'xarp1 xbass xdr2 xflae'),
(FI['wahl']-.3,N2,'xzupf xbass xdr1 xflae herz'),
(t_('wahlmake')-.1,N2,'xarp xbass xdr2 xmot'),
(FI['fluss']-.3,N1,'xflae xzupf herz tick'),
(t_('flussriver')-.1,N2,'xarp xbass xdr3 xmot xbraam'),
(FI['bruecke']-.3,N2,'xarp xbass xdr3 xmot xflae'),
(t_('brueckebrace')-.1,N2,'xarp1 xorg xdr1 xflae'),
(GO,N1,'xflae xorg xbraam'),
(t_('wasserfloat')-.1,N3,'xarp xbass xdr2 xflae xmot'),
(FI['rettung']-.3,N3,'xarp1 xbass xdr2 xflae xmot'),
(t_('rettungalive')+.5,N3,'xarp xbass xdr3 xmot xmot2 xflae xbraam'),
(FI['frage']-.25,N1,'xarp xbass xdr2 xmot'),
(J['end']+.15,None,'')]
ANSTIEG=[(t_('vogeleng')+.45,1.3,.28),(t_('flussriver')-.1,.9,.24),(PH-.03,1.4,.4),(t_('rettungalive')+.5,.9,.22),(FI['frage']-.25,.8,.22)]
LEISE=[(t_('vogeleng')+.3,LN['vogel'][0]['e'],.7),(GO,LN['wasser'][0]['e'],.75),(FI['rettung'],t_('rettungalive')+.45,.7)]

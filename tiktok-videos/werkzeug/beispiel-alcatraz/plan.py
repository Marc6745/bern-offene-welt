# Musik «Ausbruch-Jazz»: fis-Moll, 138 Schlaege, laufender Kontrabass, Besen, gestopfte Trompete, Vibraphon
BEAT=60/138
AKK={'F#m':(30,[57,61,66]),'D':(38,[57,62,66]),'Bm':(35,[59,62,66]),'C#':(37,[56,61,65]),'A':(33,[57,61,64]),'E':(40,[56,59,64])}
J1=['F#m','F#m','D','C#'];J2=['F#m','Bm','D','C#'];J3=['D','E','F#m','A']
ARP=[0,-1,1,-1,2,-1,3,1];ARP=[0,1,2,3,4,3,2,1];ARPART='glas'
BASSR=[(0,.5),(2,.5)]
MOTIV=[[(0,3,.5),(1,4,.5),(1.5,3,.5),(2.5,5,1)],[(.5,4,.5),(1,3,1),(2.5,2,1)],[(0,3,.5),(1,4,.5),(1.5,5,.5),(2.5,6,1.5)],[(0,5,1),(1.5,4,.5),(2,3,1.5)]]
DRUM={1:([0],[],8),2:([0,2.5],[1,3],8),3:([0,1.5,2.5],[1,3],16)}
SOLO=59;SOLO2=11;FLAE=48;ZUPF=32;ENDE=(30,42,54)
MIXX={'zupf':(32,1.1,.18),'solo':(59,.75,.45),'solo2':(11,.6,.5),'flae':(48,.42,.5)}
SEC=[(0.0,J1,'xzupf xdr3 xmot xbraam'),
(FI['start']-.3,J1,'xzupf xdr1 xflae xmot2'),
(FI['plan']-.3,J2,'xzupf xdr2 xmot'),
(t_('planwall')-.1,J2,'xzupf xdr3 xmot xmot2'),
(FI['kopf']-.3,J1,'xzupf xdr2 xmot2'),
(FI['raft']-.3,J2,'xzupf xdr2 xmot'),
(t_('raftraft')-.1,J3,'xzupf xdr3 xmot xmot2 xflae'),
(FI['nacht']-.3,J1,'xzupf tick xflae herz'),
(t_('nachtroof')-.8,J2,'xzupf xdr2 xflae xmot'),
(t_('nachtlight')-.8,J2,'xzupf xbass xdr3 xmot xflae'),
(GO,J1,'xzupf tick'),
(t_('morgenroll')+.3,J2,'xzupf xbass xdr3 xmot xmot2 xflae xbraam'),
(FI['suche']-.3,J2,'xzupf xbass xdr2 xmot xflae'),
(t_('suchemen')-.1,J1,'xzupf tick xflae herz'),
(FI['frage']-.25,J1,'xzupf xbass xdr3 xmot xmot2'),
(J['end']+.15,None,'')]
ANSTIEG=[(t_('planwall')-.1,.7,.16),(PH-.03,1.6,.36),(t_('morgenroll')+.3,.9,.24),(FI['frage']-.25,.8,.2)]
LEISE=[]

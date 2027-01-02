# Musik «Elektro-Puls»: e-Moll, 138 Schlaege, Synth-Arpeggio, Bass, Waldhorn-Motiv
BEAT=60/138
AKK={'Em':(28,[59,64,67]),'C2':(36,[60,64,67]),'G':(31,[59,62,67]),'D2':(38,[57,62,66]),'Am2':(33,[60,64,69]),'B':(35,[59,63,66])}
E1=['Em','Em','C2','B'];E2=['Em','C2','Am2','B'];E3=['C2','D2','Em','G']
ARP=[0,2,3,1,4,3,2,5];ARPART='saege'
BASSR=[(0,.45),(.75,.4),(1.5,.4),(2,.45),(2.75,.4),(3.5,.4)]
MOTIV=[[(0,2,1.5),(1.5,3,.5),(2,1,2)],[(0,0,1),(1,1,1),(2,2,2)],[(0,4,1.5),(1.5,3,.5),(2,2,2)],[(0,1,3),(3,2,1)]]
DRUM={1:([0],[],8),2:([0,1.75,2.5],[2],8),3:([0,.75,2,2.75],[1,3],16)}
SOLO=60;SOLO2=48;FLAE=89;ZUPF=11;ENDE=(28,40,52)
SEC=[(0.0,E1,'xarp xbass xdr2 xbraam'),
(t_('hookdays')-.1,E1,'xorg xzupf herz'),
(FI['mine']-.3,E1,'xarp1 xbass tick xflae'),
(t_('minerock')-.05,E2,'xarp xbass xdr2 xmot xbraam'),
(t_('minecol')-.02,E2,'xarp xbass xdr3 xmot xbraam'),
(GO,E1,'xflae herz xzupf'),
(LN['food'][1]['t']-.2,E2,'xflae xzupf tick xarp1'),
(FI['such']-.3,E2,'xarp xbass xdr1 xmot'),
(t_('suchnone')-.1,E2,'xarp1 xflae herz'),
(FI['zettel']-.3,E2,'xarp1 xbass xdr1 xflae'),
(t_('zettelnote')-.1,E1,'xflae xzupf herz'),
(t_('zettelall')-.05,E3,'xarp xbass xdr3 xmot2 xmot xflae xbraam'),
(FI['kapsel']-.3,E2,'xarp xbass xdr1 tick'),
(t_('kapselcap')-.1,E2,'xarp xbass xdr2 xmot'),
(FI['raus']-.3,E3,'xarp xbass xdr2 xmot xflae'),
(t_('rausup')-.05,E3,'xarp xbass xdr3 xmot2 xmot xflae xbraam'),
(FI['ende']-.3,E1,'xflae xzupf herz'),
(t_('endeback')-.05,E3,'xarp xbass xdr2 xmot2 xflae'),
(FI['frage']-.25,E1,'xarp xbass xdr2 xbraam'),
(J['end']+.15,None,'')]
ANSTIEG=[(t_('hooktrap'),1.2,.28),(t_('minecol'),1.6,.35),(PH-.03,1.2,.4),(t_('zettelall')-.05,1.5,.35),(t_('rausup')-.05,1.4,.32),(FI['frage']-.25,.9,.28)]
LEISE=[(t_('minerock')-.1,LN['mine'][1]['e'],.7)]

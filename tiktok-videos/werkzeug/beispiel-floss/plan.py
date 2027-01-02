# Musik «Trommeln und Cello»: c-Moll, 100 Schlaege, grosse Trommeln, Cello-Motiv, Zupfstreicher, Glas
BEAT=.6
AKK={'Cm':(36,[60,63,67]),'Ab':(32,[60,63,68]),'Fm':(41,[60,65,68]),'G7':(31,[59,62,67]),'Eb':(39,[58,63,67]),'Bb3':(34,[58,62,65])}
S1=['Cm','Cm','Ab','G7'];S2=['Cm','Ab','Fm','G7'];S3=['Ab','Bb3','Cm','Eb']
ARP=[0,1,2,1,3,1,2,4];ARPART='glas'
BASSR=[(0,1.4),(1.5,.45),(2,1.4),(3.5,.45)]
MOTIV=[[(0,3,2),(2,2,1),(3,1,1)],[(0,2,1.5),(1.5,1,.5),(2,0,2)],[(0,1,1),(1,2,1),(2,3,2)],[(0,4,1),(1,3,1),(2,2,2)]]
SOLO=42;SOLO2=68;FLAE=49;ZUPF=45;ENDE=(24,36,48)
MIXX={'solo':(42,1.0,.45),'zupf':(45,.7,.3),'flae':(49,.55,.5)}
SEC=[(0.0,S1,'toms3 xmot xorg xzupf xbraam'),
(t_('hookalone')-.1,S1,'xarp1 xflae herz'),
(FI['schiff']-.3,S1,'xzupf xmot tick xflae'),
(t_('schifftorp')+1.0,S2,'toms3 xmot xorg xzupf xbraam'),
(GO,S1,'xarp1 xflae'),
(FI['leer']-.3,S2,'xmot xflae toms1 tick'),
(FI['haken']-.3,S2,'xzupf xarp1 toms1 tick xorg'),
(t_('hakenfish')-.1,S3,'xzupf xarp toms2 xmot xflae'),
(FI['hai']-.3,S1,'xzupf toms2 xorg tick'),
(t_('haishark')-.05,S2,'toms3 xmot xorg xzupf xflae xbraam'),
(FI['tage']-.3,S2,'xarp1 xmot herz xflae'),
(FI['land']-.3,S3,'xzupf toms2 xorg xmot'),
(t_('landmen')-.1,S3,'toms3 xmot xmot2 xflae xzupf xarp xorg xbraam'),
(FI['ende']-.3,S3,'xmot xflae xarp1'),
(FI['frage']-.25,S1,'toms3 xmot xorg xzupf xbraam'),
(J['end']+.15,None,'')]
ANSTIEG=[(t_('schifftorp')+1.0,1.7,.3),(PH-.03,1.1,.35),(t_('haishark'),1.5,.35),(t_('landmen')-.1,1.7,.38),(FI['frage']-.25,.9,.26)]
LEISE=[(t_('schifftorp')+.3,LN['schiff'][1]['e'],.72)]

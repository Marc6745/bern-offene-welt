# Musik «Weltraum-Orgel»: h-Moll, 116 Schlaege, Kirchenorgel, Chor, tiefe Schlaege
BEAT=60/116
AKK={'Bm':(35,[59,62,66]),'G':(31,[59,62,67]),'D':(38,[57,62,66]),'A':(33,[57,61,64]),'Em':(40,[59,64,67]),'Fs':(30,[58,61,66])}
O1=['Bm','Bm','G','Fs'];O2=['Bm','G','Em','Fs'];O3=['G','A','Bm','D']
ARP=[0,2,3,2,4,2,3,2];ARPART='glas'
BASSR=[(0,1.9),(2,1.9)]
MOTIV=[[(0,2,2),(2,3,2)],[(0,4,3),(3,3,1)],[(0,3,2),(2,2,2)],[(0,1,4)]]
SOLO=52;SOLO2=60;FLAE=52;ZUPF=19;ENDE=(23,35,47)
MIXX={'zupf':(19,.62,.45),'solo':(48,.7,.5),'solo2':(60,.55,.5),'flae':(52,.5,.6)}
SEC=[(0.0,O1,'xzupf xorg toms1 xbraam'),
(t_('hookex')+.5,O1,'xzupf xorg toms3 xmot xbraam'),
(FI['start']-.3,O2,'xzupf xbass toms1 tick xflae'),
(FI['knall']-.3,O1,'xzupf xorg tick'),
(t_('knallup')+.35,O2,'xzupf xorg toms3 xmot xflae xbraam'),
(FI['boot']-.3,O1,'xarp1 xflae herz'),
(t_('bootthree')-.1,O2,'xzupf xorg toms1 xflae'),
(FI['mond']-.3,O2,'xzupf xbass tick xmot xflae'),
(t_('mondaround')-.1,O3,'xzupf xbass toms2 xmot xflae'),
(FI['filter']-.3,O1,'xzupf tick herz xorg'),
(t_('filterfilter')-.1,O2,'xzupf xbass toms2 xmot'),
(FI['heim']-.3,O2,'xzupf xbass toms2 xmot xflae tick'),
(t_('heimburn')-.1,O2,'xzupf xorg toms3 xmot xmot2 xflae xbraam'),
(GO,O3,'xarp1 xflae'),
(t_('schirmchutes')-.1,O3,'xzupf xorg toms3 xmot xmot2 xflae xbraam'),
(FI['frage']-.25,O1,'xzupf xorg toms2 xmot'),
(J['end']+.15,None,'')]
ANSTIEG=[(t_('hookex')+.5,1.5,.3),(t_('knallup')+.35,1.5,.32),(PH-.03,1.6,.4),(t_('schirmchutes')-.1,.8,.3),(FI['frage']-.25,.9,.24)]
LEISE=[(t_('heimburn'),PH,.75),(t_('schirmchutes')-.3,t_('schirmchutes')+1,.6)]

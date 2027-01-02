# Musik «Shanty-Stampfer»: es-Moll, 118 Schlaege, Akkordeon, Fiedel, Stampfen und Klatschen, tiefer Chor
BEAT=60/118
AKK={'Ebm':(39,[58,63,66]),'B':(35,[59,63,66]),'Db':(37,[56,61,65]),'Gb':(30,[58,61,66]),'Abm':(32,[59,63,68]),'Bb':(34,[58,62,65])}
S1=['Ebm','Ebm','B','Bb'];S2=['Ebm','Db','Abm','Bb'];S3=['B','Db','Ebm','Gb']
ARP=[0,1,2,1,0,2,1,2];ARPART='saege'
BASSR=[(0,.8),(2,.8),(3,.5)]
MOTIV=[[(0,3,.5),(.5,3,.5),(1,4,.5),(1.5,3,.5),(2,5,1),(3,4,1)],[(0,3,.5),(.5,2,.5),(1,1,1),(2,2,2)],[(0,4,.5),(.5,4,.5),(1,5,.5),(1.5,4,.5),(2,3,1),(3,2,1)],[(0,1,.5),(.5,2,.5),(1,3,3)]]
DRUM={1:([0,2],[],0),2:([0,.5,2,2.5],[1,3],0),3:([0,.5,2,2.5],[1,1.75,3,3.75],8)}
SOLO=40;SOLO2=21;FLAE=52;ZUPF=21;ENDE=(27,39,51)
MIXX={'zupf':(21,.5,.25),'solo':(40,.8,.4),'solo2':(21,.5,.35),'flae':(52,.6,.6)}
SEC=[(0.0,S1,'xzupf xbass xdr3 xmot xflae xbraam'),
(FI['eins']-.3,S1,'xzupf xbass xdr2 xmot'),
(t_('einswar')+.5,S2,'xzupf xbass xdr3 xmot xflae toms2 xbraam'),
(FI['zwei']-.3,S2,'xzupf xbass xdr2 xmot'),
(t_('zweiberg')+.4,S2,'xzupf xbass xdr3 xflae toms2 xbraam'),
(t_('zweibaby')-.8,S1,'xflae xarp1 herz'),
(FI['drei']-.3,S2,'xzupf xbass xdr2 xmot'),
(t_('dreiboom')+.5,S2,'xzupf xbass xdr3 xmot xflae toms3 xbraam'),
(FI['prop']-.3,S1,'xzupf xbass xdr3 toms2 xflae'),
(GO,S1,'xflae herz'),
(t_('kopfup')-.1,S3,'xzupf xbass xdr3 xmot xmot2 xflae xbraam'),
(FI['ende']-.3,S2,'xzupf xbass xdr2 xmot'),
(t_('endework')-.1,S3,'xzupf xbass xdr3 xmot xmot2 xflae'),
(FI['frage']-.25,S1,'xzupf xbass xdr3 xmot'),
(J['end']+.15,None,'')]
ANSTIEG=[(t_('einswar')+.5,1.0,.2),(t_('zweiberg')+.4,1.1,.22),(t_('dreiboom')+.5,1.2,.26),(PH-.03,1.3,.34),(t_('kopfup')-.1,1.0,.24),(FI['frage']-.25,.8,.2)]
LEISE=[]

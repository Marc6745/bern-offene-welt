# Musik «Funk-Krimi»: gis-Moll, 112 Schlaege, Clavinet, Slap-Bass, Blaeser, Jazzgitarre, siebziger Jahre
BEAT=60/112
AKK={'G#m':(32,[59,63,68]),'E':(28,[59,64,68]),'C#m':(37,[56,61,64]),'D#':(39,[55,58,63]),'F#':(30,[58,61,66]),'B':(35,[59,63,66])}
S1=['G#m','G#m','C#m','D#'];S2=['G#m','F#','E','D#'];S3=['E','F#','G#m','B']
ARP=[0,2,1,2,0,1,2,1];ARPART='rechteck'
BASSR=[(0,.4),(.75,.25),(1.5,.4),(2.25,.25),(2.75,.25),(3.5,.4)]
MOTIV=[[(0,4,.25),(.25,4,.25),(.75,5,.4),(1.5,3,.4),(2.5,4,.9)],[(0,4,.25),(.75,2,.4),(1.5,3,.9),(3,1,.5)],[(0,5,.25),(.25,5,.25),(.75,6,.4),(1.5,4,.4),(2.5,5,.9)],[(0,3,.4),(.75,3,.4),(1.5,2,.4),(2.25,1,1.4)]]
DRUM={1:([0,2.5],[1,3],8),2:([0,.75,2.5],[1,3],16),3:([0,.75,1.75,2.5,3.25],[1,3],16)}
SOLO=61;SOLO2=26;FLAE=48;ZUPF=7;ENDE=(32,44,56)
MIXX={'zupf':(7,.6,.15),'solo':(61,.75,.35),'solo2':(26,.6,.4),'flae':(48,.55,.55)}
SEC=[(0.0,S1,'xzupf xbass xdr3 xmot xbraam'),
(FI['eins']-.25,S1,'xzupf xbass xdr2'),
(t_('einsname')-.1,S1,'xzupf xbass xdr2 xmot2'),
(FI['zwei']-.25,S2,'xbass xflae tick xdr1'),
(t_('zweibomb')+.4,S2,'xzupf xbass xdr3 xflae toms1'),
(FI['drei']-.25,S1,'xzupf xbass xdr2 xmot'),
(FI['vier']-.25,S2,'xbass xflae xarp1 tick herz'),
(t_('vierstorm')+.4,S2,'xzupf xbass xdr3 xflae toms2 xbraam'),
(t_('vierstairs')-.1,S2,'xzupf xbass xdr3 xflae toms3 xarp1'),
(GO,S1,'xzupf xbass xdr3 xmot xflae xbraam'),
(FI['bub']-.25,S3,'xzupf xbass xmot2 xflae'),
(t_('bubgeld')-.1,S3,'xzupf xbass xdr3 xmot xmot2 xflae'),
(FI['ende']-.25,S2,'xzupf xbass xdr2 xflae'),
(FI['frage']-.25,S1,'xzupf xbass xdr3 xmot'),
(J['end']+.15,None,'')]
ANSTIEG=[(t_('zweibomb')+.4,1.0,.2),(t_('vierstorm')+.4,1.0,.22),(PH-.03,1.6,.34),(t_('bubgeld')-.1,.9,.2),(FI['frage']-.25,.8,.2)]
LEISE=[]

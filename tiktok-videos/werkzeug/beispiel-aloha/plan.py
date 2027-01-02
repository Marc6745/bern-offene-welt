# Musik «Insel-Sturm»: e-phrygisch, 144 Schlaege, Taiko, Stahltrommel, Panfloete, Gitarrenzupfer, Tremolo-Streicher
BEAT=60/144
AKK={'Ex':(28,[59,64,67]),'Fx':(29,[60,65,69]),'Gx':(31,[59,62,67]),'Amx':(33,[60,64,69]),'Dmx':(38,[57,62,65]),'Cx':(36,[60,64,67])}
S1=['Ex','Ex','Fx','Ex'];S2=['Ex','Fx','Gx','Fx'];S3=['Cx','Gx','Amx','Fx']
ARP=[0,1,2,1,3,2,1,2];ARPART='glas'
BASSR=[(0,.45),(1,.2),(1.5,.45),(2.5,.45),(3,.2),(3.5,.45)]
MOTIV=[[(0,2,.5),(.5,3,.5),(1,4,.5),(1.5,3,.5),(2,5,.75),(2.75,4,.25),(3,3,1)],[(0,2,.5),(.5,3,.5),(1,2,.5),(1.5,1,.5),(2,2,2)],[(0,3,.5),(.5,4,.5),(1,5,.5),(1.5,4,.5),(2,6,1),(3,5,1)],[(0,4,.75),(.75,3,.75),(1.5,2,.5),(2,3,2)]]
DRUM={1:([0,1.5,3],[2],0),2:([0,.75,1.5,2.5,3.25],[2],8),3:([0,.5,1.5,2,2.5,3.5],[1,3],16)}
SOLO=114;SOLO2=75;FLAE=44;ZUPF=24;ENDE=(28,40,52)
MIXX={'zupf':(24,.65,.25),'solo':(114,.75,.35),'solo2':(75,.5,.5),'flae':(44,.6,.55)}
SEC=[(0.0,S1,'xzupf xbass xdr3 xmot xflae xbraam'),
(FI['eins']-.25,S3,'xzupf xbass xdr2 xmot'),
(t_('einscrack')-.1,S1,'xflae xdr1 tick herz'),
(FI['zwei']-.25,S2,'xzupf xbass xdr2 xflae'),
(t_('zweibang')+.02,S2,'xzupf xbass xdr3 xflae toms3 xbraam'),
(FI['drei']-.25,S2,'xzupf xbass xdr3 xmot xflae toms2'),
(FI['vier']-.25,S1,'xbass xflae xdr1 tick xarp1'),
(t_('viereng')+.3,S2,'xzupf xbass xdr3 xflae toms2 xbraam'),
(GO,S2,'xzupf xbass xdr3 xflae toms2 xarp1'),
(t_('landdown')-.05,S3,'xzupf xbass xdr3 xmot xmot2 xflae xbraam'),
(FI['leb']-.25,S3,'xzupf xbass xdr2 xmot2 xflae'),
(FI['frage']-.25,S1,'xzupf xbass xdr3 xmot'),
(J['end']+.15,None,'')]
ANSTIEG=[(t_('zweibang'),1.4,.26),(t_('viereng')+.3,1.0,.2),(PH-.03,1.4,.3),(t_('landdown')-.05,1.3,.28),(FI['frage']-.25,.8,.2)]
LEISE=[]

# Musik «Abgrund»: g-Moll, 174 Schlaege, verzerrte Gitarre, schweres Banjo, Posaunen, Taiko, Tremolo-Streicher
BEAT=60/174
AKK={'Gq':(31,[58,62,67]),'Abq':(32,[56,60,63]),'Ebq':(27,[58,63,67]),'Cq':(36,[55,60,63]),'Dq':(38,[57,62,66]),'Bbq':(34,[58,62,65]),'Fq':(29,[57,60,65])}
S1=['Gq','Gq','Abq','Gq'];S2=['Gq','Abq','Ebq','Dq'];S3=['Ebq','Bbq','Fq','Gq']
ARP=[0,0,2,0,1,0,2,3];ARPART='saege'
BASSR=[(0,.4),(.5,.4),(1,.4),(1.5,.4),(2,.4),(2.5,.4),(3,.4),(3.5,.4)]
MOTIV=[[(0,0,1.5),(1.5,1,.5),(2,2,2)],[(0,3,1),(1,2,1),(2,1,2)],[(0,0,1),(1,2,1),(2,3,1),(3,4,1)],[(0,2,3),(3,1,1)]]
DRUM={1:([0,1.5],[],0),2:([0,1.5,2,3.5],[1,3],8),3:([0,.5,1.5,2,2.5,3.5],[1,3],16)}
SOLO=57;SOLO2=30;FLAE=44;ZUPF=105;ENDE=(31,43,55)
MIXX={'zupf':(105,.42,.15),'solo':(57,.6,.4),'solo2':(30,.3,.3),'flae':(44,.6,.55)}
SEC=[(0.0,S1,'xzupf xbass xdr3 xmot xflae xarp1 toms2 xbraam'),
(FI['eins']-.2,S1,'xzupf xbass xdr2'),
(t_('einsdeep')-.1,S1,'xbass xflae xdr1 herz tick'),
(FI['zwei']-.2,S2,'xzupf xbass xdr2 xflae'),
(t_('zweithr')+.75,S2,'xzupf xbass xdr3 xflae xarp1 toms3 xbraam'),
(t_('dreiwhirl')+.5,S2,'xzupf xbass xdr3 xmot xflae toms3 xbraam'),
(FI['fisch']-.2,S2,'xzupf xbass xdr3 xarp1 toms2'),
(FI['vier']-.2,S2,'xzupf xbass xdr3 xmot xmot2 xflae toms3 xbraam'),
(t_('vierrise')-1.2,S1,'xbass xflae xdr2 xarp1 herz toms2'),
(FI['quiet']-.1,S1,'xflae herz tick'),
(GO,S2,'xzupf xbass xdr3 xmot xflae xarp1 toms3 xbraam'),
(t_('liftalive')-.1,S3,'xzupf xbass xdr3 xmot xmot2 xflae xbraam'),
(FI['bar']-.2,S3,'xzupf xbass xdr2 xmot'),
(FI['frage']-.2,S1,'xzupf xbass xdr3 xmot xflae'),
(J['end']+.15,None,'')]
ANSTIEG=[(t_('zweithr')+.75,1.0,.2),(FI['fisch']-.2,.8,.16),(t_('vierrig')+.8,.8,.16),(PH-.03,1.8,.36),(t_('liftalive')-.1,1.3,.28),(FI['frage']-.2,.8,.2)]
LEISE=[]

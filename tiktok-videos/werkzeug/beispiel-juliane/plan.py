SEC=[(0.0,TENSE,'puls ost clu herz braam toms1'),
(t_('hooklived')-.05,TENSE,'note herz'),
(FI['plane']-.35,TENSE,'puls1 tick clu1 note'),
(LN['plane'][1]['t']-.2,TEN2,'puls1 tick clu1 herz note'),
(FI['storm']-.35,TENSE,'puls ost clu toms1 braam'),
(t_('stormbolt')-.05,TENSE,'puls ost clu toms2 braam'),
(t_('stormbreak')-.02,TEN2,'puls ost clu toms3 braam horn'),
(FI['fall']-.3,TEN2,'puls ost clu toms3 braam horn'),
(GO,TENSE,'note clu1 herz'),
(LN['wake'][1]['t']-.15,TENSE,'note clu1 herz puls1 cel'),
(FI['rule']-.35,TEN2,'puls1 tick cel ost1'),
(FI['walk']-.35,TEN2,'puls ost tick toms1 cel'),
(FI['hut']-.35,TEN2,'puls ost clu toms2 tick'),
(LN['hut'][1]['t']-.2,TEN2,'puls ost clu toms2 braam'),
(t_('hutfound')-.05,LIFT,'puls ost toms3 pad hi horn choir braam'),
(FI['end']-.35,TENSE,'note herz clu1'),
(t_('endonly')-.1,TENSE,'note herz clu1 cel'),
(FI['frage']-.3,TENSE,'puls ost tick toms2 clu braam'),
(J['end']+.15,None,'')]
# Spannungs-Anstiege: (Zielzeit, Dauer, Staerke)
ANSTIEG=[(t_('hookfell'),1.6,.3),(t_('stormbolt')-.05,1.5,.4),(t_('stormbreak'),1.3,.35),(PH-.03,1.7,.5),(t_('hutfound')-.05,1.8,.4),(t_('endonly')-.1,1.4,.22),(FI['frage']-.3,1.0,.3)]
# leisere Musik: (von, bis, Faktor)
LEISE=[(FI['fall']-.1,LN['fall'][0]['e']-.1,.62)]

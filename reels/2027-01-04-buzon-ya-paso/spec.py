# Reel: Buzón: ya pasó el 31 y no lo activaste (propuesto lun 4 ene 2027). TEMA HOT: RMF 2027 (DOF 29 dic 2026) movió la multa a 2028. Skill ig-reel: gancho #10 If This, Then Watch (61.2), loop "31".
S = [
    (0.0, 'v', 'fecha_limite', 0.0, 'punch'),
    (at('tengo') - .1, 'v', 'pulgares', 0.0, 'whip'),
    (at('el') - .1, 'v', 'senala', 0.0, 'blur'),
    (at('pero') - .1, 'v', 'ojo', 0.0, 'zoom'),
    (at('y') - .1, 'v', 'cuenta_efectivo', 0.0, 'whip'),
    (at('entonces') - .1, 'v', 'no_se', 0.0, 'whip'),
    (at('no', 2) - .1, 'v', 'no', 0.0, 'zoom'),
    (at('ahí') - .1, 'v', 'carta_sat', 0.0, 'whip'),
    (at('si') - .1, 'v', 'papeles', 0.0, 'whip'),
    (at('entra') - .1, 'v', 'portal', 0.0, 'blur'),
    (at('registra') - .1, 'v', 'telefono', 0.0, 'whip'),
    (at('y', 3) - .1, 'v', 'escribe', 0.0, 'whip'),
    (at('no', 4) - .1, 'g', 'cta', 0, 'zoom'),
]
key = [
    (0.0, at('el') - .15, [('¿NO ACTIVASTE', 0.05, '#fff', 100), ('TU BUZÓN', at('buzón'), YEL, 140), ('ANTES DEL 31?', at('31'), '#fff', 110)], 'top'),
    (at('el'), at('pero') - .15, [('EL SAT MOVIÓ', at('el'), '#fff', 96), ('LA MULTA', at('multa'), '#fff', 120), ('HASTA 2028', at('2028'), YEL, 130)], 'top'),
    (at('pero'), at('entonces') - .15, [('PERO OJO:', at('pero'), YEL, 110), ('LA OBLIGACIÓN SIGUE', at('obligación'), '#fff', 96), ('MULTA: HASTA $13 MIL', at('13'), YEL, 96)], 'top'),
    (at('si'), at('entra') - .15, [('SIN BUZÓN', at('si'), '#fff', 110), ('NI TE ENTERAS', at('ni'), YEL, 110)], 'top'),
]
CTA = dict(l1='¿NO SABES SI', l2='EL TUYO QUEDÓ?', pill='ESCRÍBENOS', tail='no lo dejes para 2028...',
           t1=at('no', 4), t2=at('escríbenos'), t3=at('ya'))
LOGO_HIDE = at('no', 4) - .15
CAPS_END = at('no', 4) - .15
MONEY = []

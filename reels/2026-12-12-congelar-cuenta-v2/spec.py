# v2 con skill ig-reel (gancho #11 Numbered, loop "SAT ... cuenta ... tres casos")
S = [
    (0.0, 'v', 'banco', 0.0, 'punch'),
    (at('pero') - .1, 'v', 'senala', 0.0, 'whip'),
    (at('y') - .1, 'v', 'sobre_dinero', 0.0, 'whip'),
    (at('uno') - .1, 'v', 'carta_sat', 0.0, 'whip'),
    (at('pagaste', 1, 3) - .1, 'v', 'papeles', 0.0, 'whip'),
    (at('dos') - .1, 'v', 'lupa', 0.0, 'whip'),
    (at('tres', 2) - .1, 'v', 'pensando', 0.0, 'whip'),
    (at('quitan', 1, 2) - .1, 'v', 'no_se', 0.0, 'blur'),
    (at('inmovilizan', 1, 2) - .1, 'v', 'cuenta_efectivo', 0.0, 'whip'),
    (at('ten') - .1, 'v', 'portal', 0.0, 'whip'),
    (at('riesgo', 1, 3) - .1, 'g', 'cta', 0, 'zoom'),
]
key = [
    (0.0, at('y') - .15, [('EL SAT SÍ PUEDE', 0.05, '#fff', 96), ('CONGELAR TU CUENTA', at('congelar'), YEL, 92), ('SOLO EN 3 CASOS', at('pero'), '#fff', 90)], 'top'),
    (at('y'), at('uno') - .15, [('¿DEPÓSITO GRANDE?', at('depósito'), '#fff', 90), ('NO ES CAUSA', at('grande'), RD, 110)], 'top'),
    (at('uno'), at('quitan', 1, 2) - .15, [('1. DEUDA DEFINITIVA', at('uno'), '#fff', 84), ('2. NO TE LOCALIZAN', at('dos'), '#fff', 84), ('3. NO CONTESTAS', at('tres', 2), YEL, 96)], 'top'),
    (at('quitan', 1, 2), at('ten') - .15, [('¿TE QUITAN TODO?', at('quitan', 1, 2), '#fff', 90), ('SOLO LO QUE DEBES', at('inmovilizan'), G, 90)], 'top'),
    (at('ten'), at('riesgo', 1, 3) - .15, [('DOMICILIO Y BUZÓN', at('ten'), '#fff', 90), ('AL DÍA', at('día'), YEL, 130)], 'top'),
]
CTA = dict(l1='¿TU CUENTA', l2='ESTÁ EN RIESGO?', pill='ESCRÍBENOS', tail='solo son 3 casos... y los puedes evitar', t1=at('riesgo', 1, 3), t2=at('escríbenos'), t3=at('porque'))
LOGO_HIDE = at('riesgo', 1, 3) - .15
CAPS_END = at('riesgo', 1, 3) - .15
MONEY = []

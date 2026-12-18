# Reel: Cada nivel de empresario · heredar la empresa (mié 23 dic). Skill ig-reel: gancho #14 Callout, loop "Navidad / no evites la plática".
S = [
    (0.0, 'v', 'senala', 0.0, 'punch'),
    (at('quién') - .1, 'v', 'pensando', 0.0, 'whip'),
    (at('nivel') - .1, 'v', 'no', 0.0, 'whip'),
    (at('sin') - .1, 'v', 'carta_sat', 0.0, 'blur'),
    (at('nivel', 2) - .1, 'v', 'tele', 0.0, 'whip'),
    (at('lo') - .1, 'v', 'no_se', 0.0, 'blur'),
    (at('nivel', 3) - .1, 'v', 'firmando', 0.0, 'whip'),
    (at('falta') - .1, 'v', 'llaves_arrendamiento', 0.0, 'blur'),
    (at('nivel', 4) - .1, 'v', 'sala_juntas', 0.0, 'whip'),
    (at('quién', 5) - .1, 'v', 'pizarron', 0.0, 'blur'),
    (at('se', 3) - .1, 'v', 'confiado', 0.0, 'whip'),
    (at('ojo') - .1, 'v', 'ojo', 0.0, 'zoom'),
    (at('en', 3) - .1, 'g', 'cta', 0, 'zoom'),
]
key = [
    (0.0, at('quién') - .15, [('DUEÑO DE EMPRESA', 0.05, '#fff', 90), ('NO EVITES', at('no'), YEL, 130), ('ESTA PLÁTICA', at('esta'), '#fff', 100)], 'top'),
    (at('nivel'), at('sin') - .15, [('NIVEL 1', at('nivel'), YEL, 140), ('DE ESO NO SE HABLA', at('de', 2), '#fff', 80)], 'top'),
    (at('nivel', 2), at('lo') - .15, [('NIVEL 2', at('nivel', 2), YEL, 140), ('"MIS HIJOS YA SABEN"', at('mis'), '#fff', 80)], 'top'),
    (at('nivel', 3), at('ya', 3) - .15, [('NIVEL 3', at('nivel', 3), YEL, 140), ('YA HAY TESTAMENTO', at('ya', 2), '#fff', 80)], 'top'),
    (at('nivel', 4), at('quién', 5) - .15, [('NIVEL 4', at('nivel', 4), YEL, 140), ('REGLAS CLARAS', at('tu', 2), '#fff', 90)], 'top'),
]
CTA = dict(l1='¿EN QUÉ NIVEL', l2='ESTÁS TÚ?', pill='ESCRÍBENOS', tail='y no evites la plática...', t1=at('nivel', 5), t2=at('escríbenos'), t3=at('navidad', 2))
LOGO_HIDE = at('en', 3) - .15
CAPS_END = at('en', 3) - .15
MONEY = []

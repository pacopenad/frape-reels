# v2 con skill ig-reel (gancho #20 Permission, loop "millonario")
S = [
    (0.0, 'v', 'cuenta_efectivo', 0.0, 'punch'),
    (at('se') - .1, 'v', 'llaves_arrendamiento', 0.0, 'whip'),
    (at('piénsalo') - .1, 'v', 'alcancia', 0.0, 'whip'),
    (at('quién') - .1, 'v', 'pensando', 0.0, 'blur'),
    (at('fideicomitente', 1, 1) - .1, 'v', 'confiado', 0.0, 'whip'),
    (at('quién', 2) - .1, 'v', 'lupa', 0.0, 'whip'),
    (at('fiduciario', 1, 1) - .1, 'v', 'banco', 0.0, 'whip'),
    (at('quién', 3) - .1, 'v', 'no_se', 0.0, 'whip'),
    (at('fideicomisario', 1, 1) - .1, 'v', 'sobre_dinero', 0.0, 'whip'),
    (at('ojo') - .1, 'v', 'ojo', 0.0, 'zoom'),
    (at('sirve') - .1, 'v', 'firmando', 0.0, 'whip'),
    (at('conviene', 1, 1) - .1, 'g', 'cta', 0, 'zoom'),
]
key = [
    (0.0, at('se') - .15, [('NO NECESITAS SER', 0.05, '#fff', 96), ('MILLONARIO', at('millonario'), YEL, 140)], 'top'),
    (at('piénsalo'), at('quién') - .15, [('UNA CAJA FUERTE', at('caja'), YEL, 110), ('CON INSTRUCCIONES', at('instrucciones'), '#fff', 90)], 'top'),
    (at('quién'), at('ojo') - .15, [('PONE: FIDEICOMITENTE', at('fideicomitente'), '#fff', 70), ('CUIDA: FIDUCIARIO', at('fiduciario'), '#fff', 80), ('RECIBE: FIDEICOMISARIO', at('fideicomisario'), YEL, 68)], 'top'),
    (at('ojo'), at('conviene', 1, 1) - .15, [('OJO:', at('ojo'), YEL, 130), ('NO EVITA IMPUESTOS', at('dejar'), RD, 90)], 'top'),
]
CTA = dict(l1='¿TE CONVIENE', l2='UN FIDEICOMISO?', pill='ESCRÍBENOS', tail='no es cosa de millonarios...', t1=at('conviene'), t2=at('escríbenos'), t3=at('porque'))
LOGO_HIDE = at('conviene', 1, 1) - .15
CAPS_END = at('conviene', 1, 1) - .15
MONEY = []

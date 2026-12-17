# Reel: Lo básico · Regímenes fiscales explicados fácil (dom 20 dic). Skill ig-reel: gancho #20 Permission, loop "contador".
S = [
    (0.0, 'v', 'pizarron', 0.0, 'punch'),
    (at('si') - .1, 'v', 'calculadora', 0.0, 'whip'),
    (at('trabajas') - .1, 'v', 'prisa', 0.0, 'whip'),
    (at('eres') - .1, 'v', 'sobre_dinero', 0.0, 'whip'),
    (at('vendes') - .1, 'v', 'empaca_venta', 0.0, 'whip'),
    (at('actividad') - .1, 'v', 'cliente', 0.0, 'whip'),
    (at('deduces') - .1, 'v', 'factura', 0.0, 'blur'),
    (at('tu', 3) - .1, 'v', 'tiendita', 0.0, 'whip'),
    (at('resico') - .1, 'v', 'alcancia', 0.0, 'whip'),
    (at('tienes') - .1, 'v', 'sala_juntas', 0.0, 'whip'),
    (at('persona') - .1, 'v', 'firmando', 0.0, 'whip'),
    (at('ojo') - .1, 'v', 'ojo', 0.0, 'zoom'),
    (at('sueldo') - .1, 'v', 'cuenta_efectivo', 0.0, 'whip'),
    (at('no', 2) - .1, 'g', 'cta', 0, 'zoom'),
]
key = [
    (0.0, at('si') - .15, [('NO NECESITAS SER', 0.05, '#fff', 96), ('CONTADOR', at('contador'), YEL, 150), ('4 REGÍMENES', at('cuatro'), '#fff', 100)], 'top'),
    (at('eres'), at('vendes') - .15, [('ASALARIADO', at('asalariado'), YEL, 120), ('TU PATRÓN RETIENE', at('patrón'), '#fff', 80)], 'top'),
    (at('resico'), at('tienes') - .15, [('RESICO', at('resico'), YEL, 150), ('TASA BAJA', at('tasa'), '#fff', 100), ('CASI SIN DEDUCCIONES', at('casi'), RD, 80)], 'top'),
    (at('ojo'), at('no', 2) - .15, [('OJO:', at('ojo'), YEL, 130), ('PUEDES TENER 2', at('puedes', 3), '#fff', 96), ('SUELDO + NEGOCIO', at('sueldo'), YEL, 84)], 'top'),
]
CTA = dict(l1='¿EN CUÁL', l2='ESTÁS TÚ?', pill='ESCRÍBENOS', tail='no necesitas ser contador...', t1=at('no', 2), t2=at('escríbenos'), t3=at('porque'))
LOGO_HIDE = at('no', 2) - .15
CAPS_END = at('no', 2) - .15
MONEY = []

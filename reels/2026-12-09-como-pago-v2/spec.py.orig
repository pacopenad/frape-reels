# Reel: Lo básico · ¿Cómo pago mis impuestos? · mié 9 dic 2026
# Datos: pagos mensuales a más tardar el día 17 del mes siguiente (CFF/LISR); anual personas físicas en abril, morales en marzo;
# declaración en el portal del SAT → línea de captura → pago en banco; si no pagas: recargos, actualización y multas. Validar con FPM.
S = [
    (0.0, 'v', 'pensando', 0.0, 'punch'),
    (at('abriste') - .1, 'v', 'tiendita', 0.0, 'whip'),
    (at('vendes', 1, 1) - .1, 'v', 'empaca_venta', 0.0, 'whip'),
    (at('facturas', 1, 1) - .1, 'v', 'factura', 0.0, 'whip'),
    (at('todos', 1, 1) - .1, 'v', 'confiado', 0.0, 'blur'),
    (at('nadie', 1, 2) - .1, 'v', 'pizarron', 0.0, 'blur'),
    (at('pagas') - .1, 'v', 'calculadora', 0.0, 'whip'),
    (at('pero') - .1, 'v', 'ojo', 0.0, 'zoom'),
    (at('vence') - .1, 'v', 'fecha_limite', 0.0, 'whip'),
    (at('cómo', 1, 1) - .1, 'v', 'no_se', 0.0, 'blur'),
    (at('presentas') - .1, 'v', 'portal', 0.0, 'whip'),
    (at('línea', 1, 3) - .1, 'v', 'banco', 0.0, 'whip'),
    (at('anual', 1, 2) - .1, 'v', 'declaracion', 0.0, 'blur'),
    (at('empresas') - .1, 'v', 'sala_juntas', 0.0, 'whip'),
    (at('si', 2, 1) - .1, 'v', 'carta_sat', 0.0, 'blur'),
    (at('recargos', 1, 2) - .1, 'v', 'papeles', 0.0, 'whip'),
    (at('mientras') - .1, 'v', 'prisa', 0.0, 'whip'),
    (at('secreto', 1, 1) - .1, 'v', 'alcancia', 0.0, 'blur'),
    (at('así') - .1, 'v', 'pulgares', 0.0, 'whip'),
    (at('quieres') - .1, 'g', 'cta', 0, 'zoom'),
]
key = [
    (0.0, at('abriste') - .15, [('¿LOS IMPUESTOS', 0.05, '#fff', 100), ('SE PAGAN', at('pagan'), '#fff', 90), ('UNA VEZ AL AÑO?', at('vez'), YEL, 120)], 'top'),
    (at('pero'), at('cómo', 1, 1) - .15, [('PERO OJO:', at('pero'), YEL, 120), ('VENCE EL DÍA', at('vence'), '#fff', 100), ('17', at('17'), YEL, 170)], 'top'),
    (at('personas'), at('si', 2, 1) - .15, [('FÍSICAS: ABRIL', at('personas'), '#fff', 100), ('EMPRESAS: MARZO', at('empresas'), YEL, 100)], 'top'),
    (at('secreto', 1, 1), at('así') - .15, [('EL SECRETO:', at('secreto', 1, 1), YEL, 100), ('LO DEL MES', at('pagas', 4), '#fff', 110), ('CUENTA EN LA ANUAL', at('cuenta'), YEL, 96)], 'top'),
]
extra = [
    (at('nadie', 1, 2), at('pagas') - .15, [('LO QUE NADIE', at('nadie', 1, 2), '#fff', 110), ('TE DICE...', at('dice'), YEL, 110)], 'mid'),
    (at('pagas'), at('pero') - .15, [('PAGAS', at('pagas'), '#fff', 110), ('CADA MES', at('cada'), YEL, 130)], 'low'),
    (at('recargos', 1, 2), at('mientras') - .15, [('RECARGOS', at('recargos'), '#fff', 110), ('Y MULTAS', at('multas'), YEL, 120)], 'low'),
]
CTA = dict(l1='¿QUIERES SABER', l2='CUÁNDO TE TOCA?', pill='ESCRÍBENOS', tail='a lo mejor ya te tocaba pagar...',
           t1=at('saber'), t2=at('escríbenos'), t3=at('porque'))
LOGO_HIDE = at('quieres') - .15
CAPS_END = at('quieres') - 0.15
MONEY = []

# Reel: Lo básico · ¿Qué es un fideicomiso? · dom 13 dic 2026
# Datos: LGTOC art. 381 y ss.: fideicomitente transmite bienes/derechos a una fiduciaria (institución autorizada, normalmente banco)
# para un fin lícito y determinado; fideicomisario recibe el beneficio. "No es para dejar de pagar impuestos". Validar con FPM.
S = [
    (0.0, 'v', 'pensando', 0.0, 'punch'),
    (at('seguro') - .1, 'v', 'telefono', 0.0, 'whip'),
    (at('herencia', 1, 2) - .1, 'v', 'firmando', 0.0, 'whip'),
    (at('crédito', 1, 2) - .1, 'v', 'banco', 0.0, 'whip'),
    (at('terreno', 1, 4) - .1, 'v', 'llaves_arrendamiento', 0.0, 'whip'),
    (at('suena') - .1, 'v', 'cuenta_efectivo', 0.0, 'blur'),
    (at('nadie', 1, 2) - .1, 'v', 'pizarron', 0.0, 'blur'),
    (at('piensa') - .1, 'v', 'alcancia', 0.0, 'whip'),
    (at('quién') - .1, 'v', 'no_se', 0.0, 'blur'),
    (at('fideicomitente', 1, 1) - .1, 'v', 'confiado', 0.0, 'whip'),
    (at('quién', 2) - .1, 'v', 'pensando', 0.0, 'blur'),
    (at('fiduciario', 1, 1) - .1, 'v', 'banco', 0.0, 'whip'),
    (at('quién', 3, 1) - .1, 'v', 'lupa', 0.0, 'blur'),
    (at('fideicomisario', 1, 1) - .1, 'v', 'sobre_dinero', 0.0, 'whip'),
    (at('pero') - .1, 'v', 'ojo', 0.0, 'zoom'),
    (at('sirve') - .1, 'v', 'cliente', 0.0, 'whip'),
    (at('secreto', 1, 1) - .1, 'v', 'firmando', 0.0, 'blur'),
    (at('quieres') - .1, 'g', 'cta', 0, 'zoom'),
]
key = [
    (0.0, at('seguro') - .15, [('¿QUÉ ES UN', 0.05, '#fff', 110), ('FIDEICOMISO?', at('fideicomiso'), YEL, 120)], 'top'),
    (at('piensa'), at('quién') - .15, [('UNA CAJA FUERTE', at('caja'), '#fff', 100), ('CON INSTRUCCIONES', at('instrucciones'), YEL, 96)], 'top'),
    (at('pero'), at('sirve') - .15, [('PERO OJO:', at('pero'), YEL, 120), ('NO ES PARA DEJAR', at('no'), '#fff', 96), ('DE PAGAR IMPUESTOS', at('pagar'), YEL, 92)], 'top'),
    (at('secreto', 1, 1), at('quieres') - .15, [('EL SECRETO:', at('secreto', 1, 1), YEL, 100), ('LAS REGLAS', at('reglas'), '#fff', 120), ('DEL CONTRATO', at('contrato'), YEL, 110)], 'top'),
]
extra = [
    (at('nadie', 1, 2), at('piensa') - .15, [('LO QUE NADIE', at('nadie', 1, 2), '#fff', 110), ('TE DICE...', at('dice'), YEL, 110)], 'mid'),
    (at('fideicomitente'), at('quién', 2) - .15, [('FIDEICOMITENTE', at('fideicomitente'), YEL, 92), ('PONE LOS BIENES', at('ejemplo'), '#fff', 80)], 'low'),
    (at('fiduciario'), at('quién', 3, 1) - .15, [('FIDUCIARIO', at('fiduciario'), YEL, 100), ('LOS CUIDA', at('normalmente'), '#fff', 90)], 'low'),
    (at('fideicomisario'), at('pero') - .15, [('FIDEICOMISARIO', at('fideicomisario'), YEL, 92), ('RECIBE EL BENEFICIO', at('ejemplo', 2), '#fff', 76)], 'low'),
]
CTA = dict(l1='¿QUIERES SABER', l2='SI TE CONVIENE?', pill='ESCRÍBENOS', tail='a lo mejor ya lo necesitas...',
           t1=at('saber'), t2=at('escríbenos'), t3=at('porque'))
LOGO_HIDE = at('quieres') - .15
CAPS_END = at('quieres') - 0.15
MONEY = []

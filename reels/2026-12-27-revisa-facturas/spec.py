# Reel: TEMA HOT · Revisa tus facturas antes de que cierre el año (dom 27 dic). Skill ig-reel: gancho #7 Wrong Way/Right Way, loop "no la arrastres hasta abril".
S = [
    (0.0, 'v', 'papeles', 0.0, 'punch'),
    (at('lo') - .1, 'v', 'declaracion', 0.0, 'whip'),
    (at('antes') - .1, 'v', 'fecha_limite', 0.0, 'whip'),
    (at('las') - .1, 'v', 'escribe', 0.0, 'whip'),
    (at('rfc') - .1, 'v', 'lupa', 0.0, 'blur'),
    (at('las', 2) - .1, 'v', 'factura', 0.0, 'whip'),
    (at('si') - .1, 'v', 'no', 0.0, 'whip'),
    (at('y', 2) - .1, 'v', 'pensando', 0.0, 'whip'),
    (at('se', 2) - .1, 'v', 'portal', 0.0, 'blur'),
    (at('ojo') - .1, 'v', 'ojo', 0.0, 'zoom'),
    (at('cliente', 2) - .1, 'v', 'telefono', 0.0, 'whip'),
    (at('ley') - .1, 'v', 'pizarron', 0.0, 'whip'),
    (at('pero') - .1, 'v', 'confiado', 0.0, 'blur'),
    (at('tienes') - .1, 'g', 'cta', 0, 'zoom'),
]
key = [
    (0.0, at('lo') - .15, [('¿UNA FACTURA MAL?', 0.05, '#fff', 90), ('NO LA ARRASTRES', at('no'), YEL, 104), ('HASTA ABRIL', at('hasta'), '#fff', 120)], 'top'),
    (at('antes'), at('las') - .15, [('ANTES DEL 31', at('antes'), YEL, 130), ('REVISA 2 COSAS', at('revisa'), '#fff', 100)], 'top'),
    (at('ojo'), at('ley') - .15, [('OJO:', at('ojo'), YEL, 130), ('A VECES TU CLIENTE', at('veces'), '#fff', 80), ('DEBE ACEPTAR', at('aceptar'), RD, 110)], 'top'),
    (at('pero'), at('tienes') - .15, [('CIERRA EL AÑO', at('cerrar'), '#fff', 104), ('LIMPIO', at('limpio'), YEL, 160)], 'top'),
]
CTA = dict(l1='¿DUDAS CON', l2='ALGUNA FACTURA?', pill='ESCRÍBENOS', tail='no la arrastres hasta abril...',
           t1=at('tienes'), t2=at('escríbenos'), t3=at('y', 4))
LOGO_HIDE = at('tienes') - .15
CAPS_END = at('tienes') - .15
MONEY = []

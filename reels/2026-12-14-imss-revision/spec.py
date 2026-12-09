# Gancho "sin pisar tu empresa" (Cost/Time), loop repite el gancho
S = [
    (0.0, 'v', 'lupa', 0.0, 'punch'),
    (at('desde') - .1, 'v', 'fecha_limite', 0.0, 'whip'),
    (at('tienes') - .1, 'v', 'tiendita', 0.0, 'whip'),
    (at('salió') - .3, 'v', 'papeles', 0.0, 'whip'),
    (at('ahora') - .1, 'v', 'portal', 0.0, 'blur'),
    (at('verificar') - .1, 'v', 'factura', 0.0, 'whip'),
    (at('si') - .1, 'v', 'banco', 0.0, 'whip'),
    (at('ojo') - .1, 'v', 'ojo', 0.0, 'zoom'),
    (at('cuotas') - .1, 'v', 'calculadora', 0.0, 'whip'),
    (at('cambia') - .1, 'v', 'pensando', 0.0, 'whip'),
    (at('revisa') - .1, 'v', 'escribe', 0.0, 'whip'),
    (at('comenta') - .1, 'g', 'cta', 0, 'zoom'),
]
key = [
    (0.0, at('tienes') - .15, [('EL IMSS TE REVISA', 0.05, '#fff', 84), ('EN LÍNEA', at('revisar'), YEL, 140), ('DESDE EL 3 DE DIC', at('desde'), '#fff', 72)], 'top'),
    (at('ahora'), at('si') - .15, [('REVISIÓN ELECTRÓNICA', at('ahora'), '#fff', 80), ('+ CRUCE DE FACTURAS', at('verificar'), YEL, 84)], 'top'),
    (at('si'), at('cuotas') - .15, [('¿ADEUDOS FIRMES?', at('si'), '#fff', 90), ('CUENTAS INMOVILIZADAS', at('inmovilizar'), RD, 86), ('SEGÚN EL CÓDIGO FISCAL', at('ojo'), '#fff', 60)], 'top'),
    (at('cuotas'), at('comenta') - .15, [('CUOTAS: IGUAL', at('cuotas'), '#fff', 96), ('TE ENCUENTRA MÁS RÁPIDO', at('rápido'), YEL, 76)], 'top'),
]
CTA = dict(l1='¿QUÉ TIENES', l2='QUE REVISAR?', pill='COMENTA IMSS', tail='sin pisar tu empresa', t1=at('comenta'), t2=at('revisar', 2), t3=at('antes'))
LOGO_HIDE = at('comenta') - .15
CAPS_END = at('comenta') - .15
MONEY = []

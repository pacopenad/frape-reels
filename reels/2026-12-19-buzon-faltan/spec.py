# Reel: Buzón · Faltan 12 días (cuenta regresiva, 19 dic). Cifras validadas en reels del 2 y 12 dic.
S = [
    (0.0, 'v', 'fecha_limite', 0.0, 'punch'),
    (at('qué') - .1, 'v', 'pensando', 0.0, 'whip'),
    (at('desde') - .1, 'v', 'carta_sat', 0.0, 'whip'),
    (at('de', 2) - .1, 'v', 'calculadora', 0.0, 'zoom'),
    (at('y') - .1, 'v', 'portal', 0.0, 'whip'),
    (at('si', 2) - .1, 'v', 'papeles', 0.0, 'whip'),
    (at('ya') - .1, 'v', 'lupa', 0.0, 'blur'),
    (at('ojo') - .1, 'v', 'ojo', 0.0, 'zoom'),
    (at('confirma') - .1, 'v', 'telefono', 0.0, 'whip'),
    (at('portal') - .1, 'v', 'portal', 2.0, 'whip'),
    (at('no', 5) - .1, 'g', 'cta', 0, 'zoom'),
]
key = [
    (0.0, at('qué') - .15, [('FALTAN', 0.05, '#fff', 110), ('12 DÍAS', at('12'), YEL, 170), ('BUZÓN DEL SAT', at('buzón'), '#fff', 84)], 'top'),
    (at('desde'), at('y') - .15, [('DESDE EL 1 DE ENERO', at('desde'), '#fff', 72), ('MULTA', at('multar'), RD, 150), ('$3,850 A $11,540', at('$3850'), YEL, 92)], 'top'),
    (at('ojo'), at('confirma') - .15, [('OJO:', at('ojo'), YEL, 130), ('REGISTRARLO', at('registrarlo'), '#fff', 100), ('≠ ACTIVARLO', at('activarlo'), RD, 110)], 'top'),
]
extra = [
    (at('y'), at('si', 2) - .15, [('TODO LO DEL SAT', at('todo'), '#fff', 90), ('LLEGA AHÍ', at('llega'), YEL, 110)], 'low'),
    (at('confirma'), at('no', 5) - .15, [('CONFIRMA', at('confirma'), YEL, 120), ('CORREO Y CELULAR', at('correo'), '#fff', 90)], 'low'),
]
CTA = dict(l1='¿YA QUEDÓ', l2='EL TUYO?', pill='COMENTA BUZON', tail='12 días se pasan rápido', t1=at('no', 5), t2=at('comenta'), t3=at('porque'))
LOGO_HIDE = at('no', 5) - .15
CAPS_END = at('no', 5) - .15
MONEY = []

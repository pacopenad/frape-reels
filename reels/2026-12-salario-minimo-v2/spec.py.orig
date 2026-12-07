# Reel: Salario mínimo 2027 (tema hot, anuncio de Presidencia 7 dic 2026; pendiente DOF)
# Fuente: anuncio Presidencia 7 dic 2026 (UnoTV, El Heraldo). ISR: art. 96 LISR (no retención a quien solo percibe el mínimo). Validar con FPM.
S = [
    (0.0, 'v', 'hook', 0.0, 'punch'),
    (at('hoy') - .1, 'v', 'pizarron', 0.0, 'whip'),
    (at('pasa') - .1, 'v', 'cuenta_efectivo', 0.0, 'whip'),
    (at('casi') - .1, 'v', 'calculadora', 0.0, 'whip'),
    (at('frontera', 1, 3) - .1, 'v', 'senala', 0.0, 'whip'),
    (at('eres') - .1, 'v', 'sobre_dinero', 0.0, 'blur'),
    (at('si', 1, 1) - .1, 'v', 'pulgares', 0.0, 'whip'),
    (at('tienes') - .1, 'v', 'sala_juntas', 0.0, 'zoom'),
    (at('nómina') - .1, 'v', 'papeles', 0.0, 'whip'),
    (at('quien') - .1, 'v', 'pensando', 0.0, 'blur'),
    (at('quieres') - .1, 'g', 'cta', 0, 'zoom'),
]
key = [
    (0.0, at('hoy') - .15, [('¿CUÁNTO SUBIÓ EL', 0.05, '#fff', 90), ('SALARIO', at('salario'), YEL, 150), ('MÍNIMO?', at('mínimo'), YEL, 140)], 'top'),
    (at('pasa'), at('frontera', 1, 3) - .15, [('DE $315.04', at('315'), '#fff', 110), ('A $348.12', at('348'), YEL, 130), ('AL DÍA', at('día'), '#fff', 90), ('≈ $10,600 AL MES', at('casi'), '#fff', 76)], 'top'),
    (at('frontera', 1, 3), at('eres') - .15, [('FRONTERA NORTE', at('frontera'), '#fff', 96), ('+5%', at('sube', 2), G, 140), ('$462.91 AL DÍA', at('462'), YEL, 100)], 'top'),
    (at('eres'), at('si', 1, 1) - .15, [('¿ERES TRABAJADOR?', at('eres'), '#fff', 84), ('NADIE TE PUEDE', at('nadie'), '#fff', 84), ('PAGAR MENOS', at('pagar'), YEL, 110)], 'top'),
    (at('tienes'), at('quien') - .15, [('¿TIENES EMPRESA?', at('tienes'), '#fff', 90), ('OJO:', at('ojo'), YEL, 130), ('SUBEN TUS CUOTAS', at('cuotas'), '#fff', 84)], 'top'),
]
extra = [
    (at('hoy'), at('pasa') - .15, [('DESDE EL 1 DE ENERO', at('partir'), '#fff', 84), ('+10.5%', at('sube'), G, 160)], 'low'),
    (at('casi'), at('frontera', 1, 3) - .15, [('CASI $10,600', at('casi'), YEL, 120), ('AL MES', at('mes'), '#fff', 100)], 'low'),
    (at('frontera', 1, 3), at('eres') - .15, [('FRONTERA NORTE', at('frontera'), '#fff', 96), ('$462.91', at('462'), YEL, 130), ('+5%', at('sube', 2), G, 120)], 'low'),
    (at('si', 1, 1), at('tienes') - .15, [('SI GANAS EL MÍNIMO', at('ganas'), '#fff', 84), ('NO TE RETIENEN ISR', at('retener'), G, 84)], 'low'),
    (at('quien'), at('quieres') - .15, [('QUIEN GANABA UN POCO MÁS', at('quien'), '#fff', 70), ('PUEDE QUEDAR ABAJO', at('abajo'), RD, 84)], 'low'),
]
CTA = dict(l1='¿QUIERES SABER', l2='CÓMO TE AFECTA?', pill='ESCRÍBENOS', tail='enero llega más rápido de lo que crees...',
           t1=at('saber'), t2=at('escríbenos'), t3=at('porque'))
LOGO_HIDE = at('quieres') - .15
CAPS_END = at('quieres') - 0.15
MONEY = [at('348')]

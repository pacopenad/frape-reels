# v2 con skill ig-reel (gancho #13 Before/After, loop "315")
S = [
    (0.0, 'v', 'hook', 0.0, 'punch'),
    (at('salario') - .1, 'v', 'pizarron', 0.0, 'whip'),
    (at('son') - .1, 'v', 'calculadora', 0.0, 'whip'),
    (at('frontera', 1, 2) - .1, 'v', 'senala', 0.0, 'whip'),
    (at('eres') - .1, 'v', 'sobre_dinero', 0.0, 'blur'),
    (at('si', 1, 1) - .1, 'v', 'pulgares', 0.0, 'whip'),
    (at('tienes') - .1, 'v', 'sala_juntas', 0.0, 'zoom'),
    (at('sube', 3) - .1, 'v', 'papeles', 0.0, 'whip'),
    (at('quien') - .1, 'v', 'pensando', 0.0, 'blur'),
    (at('cuánto') - .1, 'g', 'cta', 0, 'zoom'),
]
key = [
    (0.0, at('salario') - .15, [('$315 AL DÍA', 0.05, '#fff', 120), ('ENERO: $348', at('348'), YEL, 130)], 'top'),
    (at('salario'), at('frontera', 1, 2) - .15, [('+10.5%', at('sube'), G, 170), ('≈ $10,600 AL MES', at('casi'), '#fff', 84)], 'top'),
    (at('frontera', 1, 2), at('eres') - .15, [('FRONTERA NORTE', at('frontera'), '#fff', 96), ('+5%', at('sube', 2), G, 140), ('≈ $463 AL DÍA', at('463'), YEL, 100)], 'top'),
    (at('eres'), at('tienes') - .15, [('¿TRABAJADOR?', at('eres'), '#fff', 100), ('NADIE TE PAGA MENOS', at('nadie'), YEL, 84), ('MÍNIMO: SIN ISR', at('ganas'), G, 90)], 'top'),
    (at('tienes'), at('quien') - .15, [('¿EMPRESA?', at('tienes'), '#fff', 110), ('SUBE TU NÓMINA', at('sube', 3), YEL, 100), ('+ IMSS + INFONAVIT', at('cuotas'), '#fff', 84)], 'top'),
]
CTA = dict(l1='¿CUÁNTO', l2='TE TOCA A TI?', pill='ESCRÍBENOS', tail='en enero ya no son $315...', t1=at('cuánto'), t2=at('escríbenos'), t3=at('porque'))
LOGO_HIDE = at('cuánto') - .15
CAPS_END = at('cuánto') - .15
MONEY = [at('348')]

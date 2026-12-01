# Reel: RESICO sube a 5 millones en 2027 (Lo básico · tema hot) · dom 6 dic 2026
# Fuente: reforma LISR 2027 publicada en el DOF el 13 nov 2026 (arts. 113-E y 113-H), vigente 1 ene 2027. Validar con FPM.
S = [
    (0.0, 'v', 'tiendita', 0.0, 'punch'),
    (at('vendes') - .1, 'v', 'empaca_venta', 0.0, 'whip'),
    (at('dijeron', 1, 2) - .1, 'v', 'cliente', 0.0, 'whip'),
    (at('nadie', 1, 2) - .1, 'v', 'pensando', 0.0, 'blur'),
    (at('tope') - .1, 'v', 'pizarron', 0.0, 'whip'),
    (at('pero') - .1, 'v', 'ojo', 0.0, 'zoom'),
    (at('límite', 1, 1) - .1, 'v', 'calculadora', 0.0, 'whip'),
    (at('pasa') - .1, 'v', 'senala', 0.0, 'whip'),
    (at('tasas', 2, 2) - .1, 'v', 'no_se', 0.0, 'blur'),
    (at('quedan', 1, 1) - .1, 'v', 'confiado', 0.0, 'whip'),
    (at('si', 1, 1) - .1, 'v', 'carta_sat', 0.0, 'blur'),
    (at('podrías') - .1, 'v', 'pulgares', 0.0, 'whip'),
    (at('estás') - .1, 'v', 'portal', 0.0, 'whip'),
    (at('secreto', 1, 1) - .1, 'v', 'lupa', 0.0, 'blur'),
    (at('casi', 1, 2) - .1, 'v', 'papeles', 0.0, 'whip'),
    (at('gastos', 2, 2) - .1, 'v', 'factura', 0.0, 'whip'),
    (at('quieres') - .1, 'g', 'cta', 0, 'zoom'),
]
key = [
    (0.0, at('vendes') - .15, [('¿TU NEGOCIO', 0.05, '#fff', 100), ('YA NO CABE EN EL', at('ya'), '#fff', 80), ('RESICO?', at('resico'), YEL, 160)], 'top'),
    (at('pero'), at('límite', 1, 1) - .15, [('PERO OJO:', at('pero'), YEL, 120), ('DESDE ENERO', at('enero'), '#fff', 104), ('2027', at('2027'), YEL, 150)], 'top'),
    (at('secreto', 1, 1), at('casi', 1, 2) - .15, [('EL SECRETO:', at('secreto', 1, 1), YEL, 100), ('NO SIEMPRE', at('siempre', 1, 1), '#fff', 110), ('TE CONVIENE', at('conviene'), YEL, 110)], 'top'),
    (at('pasa'), at('tasas', 2, 2) - .15, [('DE 3.5', at('pasa'), '#fff', 120), ('A 5 MILLONES', at('5'), YEL, 120), ('AL AÑO', at('año', 2), '#fff', 90)], 'top'),
]
extra = [
    (at('nadie', 1, 2), at('tope') - .15, [('LO QUE NADIE', at('nadie', 1, 2), '#fff', 110), ('TE DICE...', at('dice'), YEL, 110)], 'mid'),
    (at('quedan', 1, 1), at('si', 1, 1) - .15, [('TASAS IGUAL', at('quedan'), '#fff', 100), ('1% A 2.5%', at('1', 2), YEL, 120)], 'low'),
    (at('podrías'), at('secreto', 1, 1) - .15, [('PUEDES', at('podrías'), '#fff', 110), ('REGRESAR', at('regresar'), YEL, 130)], 'low'),
]
CTA = dict(l1='¿QUIERES SABER', l2='SI TE CONVIENE?', pill='ESCRÍBENOS', tail='a lo mejor tu negocio sí cabe...',
           t1=at('saber'), t2=at('escríbenos'), t3=at('porque'))
LOGO_HIDE = at('quieres') - .15
CAPS_END = at('quieres') - 0.15
MONEY = []

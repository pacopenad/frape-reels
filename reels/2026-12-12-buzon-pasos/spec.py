# Reel: Lo básico · Cómo activar tu buzón tributario en 3 pasos (continuación del viral del 2 dic)
# Fuente: sat.gob.mx/minisitio/BuzonTributario/habilita_actualiza.html. Validar con FPM.
S = [
    (0.0, 'v', 'portal', 0.0, 'punch'),
    (at('mucha') - .1, 'v', 'confiado', 0.0, 'whip'),
    (at('no') - .3, 'v', 'no', 0.0, 'whip'),
    (at('pero') - .1, 'v', 'ojo', 0.0, 'zoom'),
    (at('sat', 1, 1) - .1, 'v', 'carta_sat', 0.0, 'whip'),
    (at('desde') - .1, 'v', 'fecha_limite', 0.0, 'whip'),
    (at('cómo') - .1, 'v', 'pizarron', 0.0, 'blur'),
    (at('uno') - .1, 'v', 'portal', 0.6, 'whip'),
    (at('efirma', 1, 1) - .1, 'v', 'efirma_usb', 0.0, 'whip'),
    (at('dos') - .1, 'v', 'telefono', 0.0, 'whip'),
    (at('tres', 2) - .1, 'v', 'lupa', 0.0, 'blur'),
    (at('abre') - .1, 'v', 'escribe', 0.0, 'whip'),
    (at('captura') - .1, 'v', 'telefono', 1.6, 'whip'),
    (at('tienes') - .1, 'v', 'fecha_limite', 1.2, 'zoom'),
    (at('borra', 1, 2) - .1, 'v', 'papeles', 0.0, 'whip'),
    (at('cómo', 2) - .1, 'v', 'pensando', 1.5, 'blur'),
    (at('configuración', 1, 1) - .1, 'v', 'portal', 2.4, 'whip'),
    (at('confirmados') - .1, 'v', 'pulgares', 0.0, 'zoom'),
    (at('quieres') - .1, 'g', 'cta', 0, 'zoom'),
]
key = [
    (0.0, at('mucha') - .15, [('¿YA LO ACTIVASTE', 0.05, '#fff', 92), ('O NADA MÁS', at('nada'), '#fff', 88), ('LO REGISTRASTE?', at('registraste'), YEL, 100)], 'top'),
    (at('pero'), at('desde') - .15, [('PERO OJO:', at('pero'), YEL, 120), ('SIN CONFIRMAR', at('confirmas'), '#fff', 104), ('SE CANCELA', at('cancela'), RD, 120)], 'top'),
    (at('tres', 2), at('abre') - .15, [('PASO 3', at('tres', 2), YEL, 140), ('EL QUE TODOS', at('todos'), '#fff', 96), ('SE SALTAN', at('saltan'), '#fff', 96), ('CONFÍRMALOS', at('confírmalos'), YEL, 110)], 'top'),
    (at('tienes'), at('cómo', 2) - .15, [('TIENES', at('tienes'), '#fff', 100), ('72 HORAS', at('72'), YEL, 150), ('O SE BORRA', at('borra'), RD, 110)], 'top'),
]
extra = [
    (at('desde'), at('cómo') - .15, [('MULTA', at('multar'), RD, 150), ('DESDE ENERO', at('enero'), '#fff', 100)], 'low'),
    (at('cómo'), at('uno') - .15, [('3 PASOS', at('tres'), YEL, 150)], 'low'),
    (at('uno'), at('dos') - .15, [('1. ENTRA', at('entra'), YEL, 120), ('E.FIRMA O CONTRASEÑA', at('efirma'), '#fff', 76)], 'low'),
    (at('dos'), at('tres', 2) - .15, [('2. REGISTRA', at('registra'), YEL, 110), ('CORREO Y CELULAR', at('correo'), '#fff', 90)], 'low'),
    (at('abre'), at('tienes') - .15, [('LINK DEL CORREO', at('link'), '#fff', 90), ('CÓDIGO POR SMS', at('código'), YEL, 90)], 'low'),
    (at('cómo', 2), at('configuración', 1, 1) - .15, [('¿YA ESTÁ', at('cómo', 2), '#fff', 110), ('ACTIVO?', at('activo'), YEL, 140)], 'low'),
    (at('configuración', 1, 1), at('quieres') - .15, [('CONFIGURACIÓN', at('configuración'), '#fff', 96), ('CONFIRMADOS', at('confirmados'), G, 120)], 'low'),
]
CTA = dict(l1='¿QUIERES SABER', l2='SI YA QUEDÓ?', pill='ESCRÍBENOS', tail='a lo mejor el SAT no...',
           t1=at('saber'), t2=at('escríbenos'), t3=at('porque'))
LOGO_HIDE = at('quieres') - .15
CAPS_END = at('quieres') - 0.15
MONEY = []

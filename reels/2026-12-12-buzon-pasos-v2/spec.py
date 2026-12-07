# v2 con skill ig-reel (gancho #1 Cost Confession, loop "$11,540")
S = [
    (0.0, 'v', 'carta_sat', 0.0, 'punch'),
    (at('registrarlo') - .1, 'v', 'no', 0.0, 'whip'),
    (at('son') - .1, 'v', 'pizarron', 0.0, 'whip'),
    (at('uno') - .1, 'v', 'portal', 0.0, 'whip'),
    (at('con') - .1, 'v', 'efirma_usb', 0.0, 'whip'),
    (at('dos') - .1, 'v', 'escribe', 0.0, 'whip'),
    (at('tres', 2) - .1, 'v', 'telefono', 0.0, 'whip'),
    (at('tienes') - .1, 'v', 'fecha_limite', 0.0, 'zoom'),
    (at('ya') - .1, 'v', 'lupa', 0.0, 'blur'),
    (at('sabes', 1, 1) - .1, 'g', 'cta', 0, 'zoom'),
]
key = [
    (0.0, at('registrarlo') - .15, [('HASTA $11,540', 0.05, YEL, 120), ('DE MULTA', at('multa'), '#fff', 110), ('POR NO CONFIRMAR', at('confirmar'), '#fff', 80)], 'top'),
    (at('registrarlo'), at('son') - .15, [('REGISTRAR ≠ ACTIVAR', at('registrarlo'), YEL, 84), ('EL SAT LO CANCELA', at('cancela'), RD, 90)], 'top'),
    (at('son'), at('tienes') - .15, [('1. ENTRA AL BUZÓN', at('uno'), '#fff', 84), ('2. CORREO Y CELULAR', at('dos'), '#fff', 80), ('3. CONFÍRMALOS', at('tres', 2), YEL, 100)], 'top'),
    (at('tienes'), at('ya') - .15, [('72 HORAS', at('tienes'), YEL, 150), ('O EMPIEZAS DE NUEVO', at('vuelves'), '#fff', 80)], 'top'),
    (at('ya'), at('sabes', 1, 1) - .15, [('¿YA QUEDÓ?', at('ya'), '#fff', 110), ('REVISA CONFIGURACIÓN', at('revisa'), YEL, 80)], 'top'),
]
CTA = dict(l1='¿NO SABES SI', l2='EL TUYO YA QUEDÓ?', pill='ESCRÍBENOS', tail='antes de que te cueste $11,540', t1=at('sabes'), t2=at('escríbenos'), t3=at('antes'))
LOGO_HIDE = at('sabes', 1, 1) - .15
CAPS_END = at('sabes', 1, 1) - .15
MONEY = []

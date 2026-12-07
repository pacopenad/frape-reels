# v2 con skill ig-reel (gancho #22 Contrarian Flip, loop "cada mes")
S = [
    (0.0, 'v', 'calculadora', 0.0, 'punch'),
    (at('los') - .1, 'v', 'pizarron', 0.0, 'whip'),
    (at('si') - .1, 'v', 'tiendita', 0.0, 'whip'),
    (at('vence') - .1, 'v', 'fecha_limite', 0.0, 'whip'),
    (at('cómo') - .1, 'v', 'confiado', 0.0, 'blur'),
    (at('presentas') - .1, 'v', 'portal', 0.0, 'whip'),
    (at('te') - .1, 'v', 'banco', 0.0, 'whip'),
    (at('anual', 1, 2) - .1, 'v', 'declaracion', 0.0, 'zoom'),
    (at('lo') - .1, 'v', 'alcancia', 0.0, 'whip'),
    (at('si', 2) - .1, 'v', 'carta_sat', 0.0, 'whip'),
    (at('quieres') - .1, 'g', 'cta', 0, 'zoom'),
]
key = [
    (0.0, at('si') - .15, [('NO ES 1 VEZ AL AÑO', 0.05, '#fff', 84), ('ES CADA MES', at('pagas', 2), YEL, 130)], 'top'),
    (at('vence'), at('cómo') - .15, [('VENCE EL DÍA', at('vence'), '#fff', 96), ('17', at('17'), YEL, 200), ('DEL MES SIGUIENTE', at('siguiente'), '#fff', 80)], 'top'),
    (at('personas'), at('lo') - .15, [('PERSONAS FÍSICAS: ABRIL', at('personas'), '#fff', 74), ('EMPRESAS: MARZO', at('empresas'), YEL, 96)], 'top'),
    (at('si', 2), at('quieres') - .15, [('SI NO PAGAS:', at('si', 2), '#fff', 96), ('RECARGOS + MULTAS', at('recargos'), RD, 96)], 'top'),
]
CTA = dict(l1='¿QUIERES SABER', l2='CUÁNTO TE TOCA?', pill='ESCRÍBENOS', tail='no es una vez al año... es cada mes', t1=at('saber'), t2=at('escríbenos'), t3=at('porque'))
LOGO_HIDE = at('quieres') - .15
CAPS_END = at('quieres') - .15
MONEY = []

# Reel: Mito o realidad · ¿El SAT te puede congelar la cuenta? · sáb 12 dic 2026
# Base: CFF 156-Bis (inmovilización por crédito fiscal firme no pagado ni garantizado, hasta el monto del crédito);
# CFF 40 fr. III y 40-A (aseguramiento precautorio si no te localizan, desapareces u obstaculizas revisiones/requerimientos).
# Un depósito grande por sí solo no es causa. Validar con FPM.
S = [
    (0.0, 'v', 'banco', 0.0, 'punch'),
    (at('viste') - .1, 'v', 'telefono', 0.0, 'whip'),
    (at('bloqueo') - .1, 'v', 'carta_sat', 0.0, 'blur'),
    (at('miedo', 1, 3) - .1, 'v', 'sobre_dinero', 0.0, 'whip'),
    (at('nadie', 1, 2) - .1, 'v', 'pizarron', 0.0, 'blur'),
    (at('sí') - .1, 'v', 'confiado', 0.0, 'whip'),
    (at('pero') - .1, 'v', 'no', 0.0, 'whip'),
    (at('pero', 2) - .1, 'v', 'ojo', 0.0, 'zoom'),
    (at('cayó') - .1, 'v', 'cuenta_efectivo', 0.0, 'whip'),
    (at('entonces') - .1, 'v', 'pensando', 0.0, 'blur'),
    (at('cuando') - .1, 'v', 'lupa', 0.0, 'whip'),
    (at('garantizaste', 1, 1) - .1, 'v', 'firmando', 0.0, 'whip'),
    (at('si', 1, 1) - .1, 'v', 'prisa', 0.0, 'blur'),
    (at('localizan', 1, 3) - .1, 'v', 'carta_sat', 0.0, 'whip'),
    (at('atiendes', 1, 2) - .1, 'v', 'papeles', 0.0, 'whip'),
    (at('quitan', 1, 2) - .1, 'v', 'd_c4', 0.0, 'blur'),
    (at('no', 7) - .1, 'v', 'no', 0.0, 'whip'),
    (at('inmovilizan', 1, 1) - .1, 'v', 'banco', 0.0, 'whip'),
    (at('secreto', 1, 1) - .1, 'v', 'portal', 0.0, 'blur'),
    (at('contestar', 1, 1) - .1, 'v', 'escribe', 0.0, 'whip'),
    (at('así') - .1, 'v', 'pulgares', 0.0, 'whip'),
    (at('quieres') - .1, 'g', 'cta', 0, 'zoom'),
]
key = [
    (0.0, at('viste') - .15, [('¿EL SAT TE PUEDE', 0.05, '#fff', 96), ('CONGELAR', at('congelar'), YEL, 140), ('TU CUENTA?', at('cuenta'), '#fff', 110)], 'top'),
    (at('pero', 2), at('entonces') - .15, [('PERO OJO:', at('pero', 2), YEL, 120), ('NO ES POR UN', at('congela'), '#fff', 96), ('DEPÓSITO', at('depósito', 2), YEL, 140)], 'top'),
    (at('solo', 2), at('secreto', 1, 1) - .15, [('SOLO HASTA', at('solo', 2), '#fff', 100), ('LO QUE DEBES', at('monto'), YEL, 110)], 'top'),
    (at('secreto', 1, 1), at('así') - .15, [('EL SECRETO:', at('secreto', 1, 1), YEL, 100), ('BUZÓN Y DOMICILIO', at('domicilio', 2), '#fff', 88), ('AL DÍA', at('día'), YEL, 130)], 'top'),
]
extra = [
    (at('sí'), at('pero', 2) - .15, [('SÍ PUEDE...', at('sí'), YEL, 120), ('PERO NO POR', at('pero'), '#fff', 96), ('CUALQUIER COSA', at('cualquier'), '#fff', 96)], 'mid'),
    (at('cuando'), at('si', 1, 1) - .15, [('DEUDA DEFINITIVA', at('definitiva'), '#fff', 96), ('SIN PAGAR', at('pagaste'), YEL, 110)], 'low'),
    (at('localizan'), at('quitan', 1, 2) - .15, [('NO TE LOCALIZAN', at('localizan'), '#fff', 90), ('NO RESPONDES', at('atiendes'), YEL, 100)], 'low'),
]
CTA = dict(l1='¿QUIERES SABER', l2='SI ESTÁS EN RIESGO?', pill='ESCRÍBENOS', tail='a lo mejor el SAT ya te mandó un aviso...',
           t1=at('saber'), t2=at('escríbenos'), t3=at('porque', 2))
LOGO_HIDE = at('quieres') - .15
CAPS_END = at('quieres') - 0.15
MONEY = []

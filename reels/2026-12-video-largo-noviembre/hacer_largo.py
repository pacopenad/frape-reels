"""Video largo horizontal (1920x1080) FRAPS. Borrador sin HyperFrames: PIL + ffmpeg.
Uso: python3 hacer_largo.py   (en esta carpeta; necesita voz.wav y words.json)
Escenas: (inicio_s, capitulo, titulo, sub, clip). Deja largo_hd.mp4 y largo_ig.mp4."""
import json, os, subprocess, textwrap
from PIL import Image, ImageDraw, ImageFont
H = os.path.dirname(os.path.abspath(__file__)); K = os.path.abspath(os.path.join(H, '../../kit'))
F = '/usr/share/fonts/opentype/inter/'
NAVY, VINO, AMAR, CREMA, ORO = '#1B2440', '#801828', '#FFD23C', '#F7F2EA', '#C9A45C'
CAPS = {1: 'EL PAQUETE 2027', 2: 'RESICO', 3: 'IVA OPCIONAL PARA RESICO', 4: 'TU BOLSILLO Y TUS ADEUDOS',
        5: 'EMPRESAS DE +50 MILLONES', 6: 'LO QUE NO CAMBIÓ', 7: 'PENDIENTES DE DICIEMBRE', 8: 'CIERRE'}
S = [
 (0.0, 1, '¿Qué cambió en tus impuestos para 2027?', 'Paquete Económico 2027 · DOF 13 de noviembre', 'hook'),
 (4.58, 1, 'Entra en vigor el 1 de enero', 'Ley de Ingresos + reforma a la Ley del ISR', 'papeles'),
 (14.52, 1, '¿Qué te toca a ti?', 'Lo que cambia · lo que no · qué hacer en diciembre', 'saluda'),
 (24.52, 2, 'RESICO personas físicas', 'El tope sube de 3.5 a 5 millones al año', 'senala'),
 (32.78, 2, 'Tasas del 1% al 2.5%', 'sobre lo que cobras, sin cambio', 'calculadora'),
 (39.94, 2, 'PERO OJO', 'Si te pasas de 5 millones, sales de RESICO', 'ojo'),
 (47.02, 2, 'Personas morales', 'RESICO se vuelve opcional y su tope sube', 'sala_juntas'),
 (52.48, 3, '¿Y el IVA?', 'Opción nueva: un porcentaje fijo de lo que cobras', 'pensando'),
 (60.42, 3, 'El detalle', 'Ya no restas el IVA de tus compras y hay que avisar al SAT a tiempo', 'lupa'),
 (65.7, 3, '¿A quién le conviene?', 'Pocas compras con IVA: puede ser. Muchas compras: normalmente no', 'escribe'),
 (73.72, 4, 'Retención por intereses', 'Baja en 2027 · los recargos se quedan igual', 'banco'),
 (83.3, 4, 'Programa de regularización', 'Adeudos de 2025 y anteriores, con perdón de multas y recargos', 'carta_sat'),
 (93.72, 4, 'Por tiempo limitado', 'Si tienes algo pendiente, este es el año', 'fecha_limite'),
 (97.92, 5, 'Si facturas más de 50 millones', 'Cambian deducciones, pérdidas y pagos provisionales', 'sala_juntas'),
 (108.42, 5, 'La buena noticia', 'Deducción inmediata para activos nuevos', 'pulgares'),
 (116.3, 6, 'Lo que NO cambió', 'Código Fiscal, IVA e IEPS: sin reforma para 2027', 'no'),
 (128.26, 6, 'IEPS', 'Las cuotas solo se actualizan por inflación', 'pizarron'),
 (132.62, 6, '¿Se acaba el efectivo?', 'No. Para casi todos, aceptar pagos digitales es voluntario', 'cuenta_efectivo'),
 (144.68, 6, '¿Bloqueo masivo de cuentas?', 'Es un mito', 'no_se'),
 (147.86, 6, 'Solo en casos concretos', 'Como un adeudo firme que no pagaste ni garantizaste', 'confiado'),
 (154.06, 7, 'Antes de que acabe el año', 'Revisa esta lista', 'papeles'),
 (156.58, 7, '1 · Aguinaldo', 'A más tardar el 20 de diciembre', 'sobre_dinero'),
 (160.34, 7, '2 · Impuestos de noviembre', 'Vencen el 17 de diciembre', 'fecha_limite'),
 (164.2, 7, '3 · Buzón tributario', 'Actívalo antes del 31 de diciembre', 'portal'),
 (169.02, 7, '4 · Facturas deducibles', 'Pide factura de tus gastos personales', 'factura'),
 (173.84, 7, '¿Y en enero?', 'Salario mínimo · Miscelánea 2027 · nueva UMA', 'escribe'),
 (182.7, 8, '¿Cómo te afecta a ti?', 'Escríbenos', 'saluda'),
]

def font(n, s): return ImageFont.truetype(F + n, s)

def wrap(d, txt, fnt, maxw):
    words, lines, cur = txt.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=fnt) <= maxw: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur); return lines

def slide(i, cap, title, sub, out):
    im = Image.new('RGB', (1920, 1080), CREMA); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 1920, 110], fill=NAVY)
    logo = Image.open(os.path.join(K, 'assets/logo_blanco.png')).convert('RGBA'); logo.thumbnail((220, 70))
    im.paste(logo, (60, 20), logo)
    d.text((1860, 55), f'CAPÍTULO {cap} · {CAPS[cap]}', font=font('Inter-ExtraBold.otf', 30), fill=CREMA, anchor='rm')
    d.rectangle([110, 300, 200, 306], fill=ORO)
    big = title in ('PERO OJO', 'Es un mito')
    ft = font('InterDisplay-Black.otf', 104 if len(title) < 22 else 88)
    y = 340
    for ln in wrap(d, title, ft, 1040):
        d.text((110, y), ln, font=ft, fill=VINO if big else NAVY); y += int(ft.size * 1.1)
    fs = font('Inter-Bold.otf', 52); y += 30
    for ln in wrap(d, sub, fs, 1040):
        d.text((110, y), ln, font=fs, fill=VINO if sub == 'Es un mito' or sub == 'Escríbenos' else '#3A4256'); y += 68
    # marco del clip
    d.rounded_rectangle([1290, 150, 1290 + 540, 150 + 860], radius=40, fill='#FFFFFF')
    d.text((110, 1030), 'Información general. Para tu caso, escríbenos.', font=font('Inter-Medium.otf', 26), fill='#8A8F9C', anchor='ls')
    im.save(out)

def ass_time(t):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f'{h}:{m:02d}:{s:05.2f}'

def subs(words, out):
    hdr = ('[Script Info]\nScriptType: v4.00+\nPlayResX: 1920\nPlayResY: 1080\n\n[V4+ Styles]\n'
           'Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n'
           'Style: S,Inter,42,&H00FFFFFF,&H00FFFFFF,&H00402418,&H00402418,1,0,0,0,100,100,0,0,3,14,0,1,110,700,92,1\n\n'
           '[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n')
    ev, chunk = [], []
    for w in words:
        chunk.append(w)
        txt = ' '.join(x['w'] for x in chunk)
        if len(chunk) >= 7 or len(txt) > 40 or w['w'][-1] in '.?!,:':
            ev.append((chunk[0]['s'], chunk[-1]['e'], txt)); chunk = []
    if chunk: ev.append((chunk[0]['s'], chunk[-1]['e'], ' '.join(x['w'] for x in chunk)))
    lines = []
    for k, (s, e, t) in enumerate(ev):
        nxt = ev[k + 1][0] if k + 1 < len(ev) else e + 0.5
        lines.append(f'Dialogue: 0,{ass_time(s)},{ass_time(min(nxt, e + 0.6))},S,,0,0,0,,{t}')
    open(out, 'w').write(hdr + '\n'.join(lines) + '\n')

def run(*a): subprocess.run(a, check=True)

if __name__ == '__main__':
    os.chdir(H); os.makedirs('tmp', exist_ok=True)
    dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', 'voz.wav']))
    words = json.load(open('words.json'))
    m = Image.new('L', (500, 820), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, 499, 819], radius=36, fill=255); m.save('tmp/mask.png')
    lst = []
    SKIP = os.environ.get("SKIP_SEG") == "1"
    for i, (t, cap, ti, su, clip) in enumerate(S):
        end = S[i + 1][0] if i + 1 < len(S) else dur + 0.4
        png = f'tmp/s{i:02d}.png'; seg = f'tmp/s{i:02d}.mp4'
        slide(i, cap, ti, su, png)
        if not SKIP: run('ffmpeg', '-y', '-v', 'error', '-loop', '1', '-framerate', '30', '-i', png,
            '-stream_loop', '-1', '-i', os.path.join(K, 'clips', clip + '.mp4'), '-loop', '1', '-i', 'tmp/mask.png',
            '-filter_complex', '[1:v]scale=500:-2,crop=500:820:0:(ih-820)/2[v];[2:v]format=gray[m];[v][m]alphamerge[c];[0:v][c]overlay=1310:170:shortest=1,format=yuv420p',
            '-t', f'{end - t:.3f}', '-r', '30', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', seg)
        lst.append(f"file '{os.path.basename(seg)}'")
    open('tmp/lista.txt', 'w').write('\n'.join(lst) + '\n')
    subs(words, 'tmp/subs.ass')
    run('ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', 'tmp/lista.txt', '-i', 'voz.wav',
        '-vf', 'ass=tmp/subs.ass', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18',
        '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', 'largo_hd.mp4')
    D = dur; VB = int(9.3 * 8 * 1024 * 1024 / D / 1000 - 96)
    run('ffmpeg', '-y', '-v', 'error', '-i', 'largo_hd.mp4', '-vf', 'scale=1280:720', '-c:v', 'libx264', '-preset', 'veryfast',
        '-b:v', f'{VB}k', '-c:a', 'aac', '-b:a', '96k', '-movflags', '+faststart', 'largo_ig.mp4')
    print('ok', dur)

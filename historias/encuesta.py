# Historias "¿Es deducible o no?" (pregunta + respuesta) y "Faltan X días", 1080x1920.
# Zonas seguras IG: textos fuera de los 250 px de arriba y de abajo.
# Uso:
#   python3 historias/encuesta.py pregunta  <salida_dir> "¿La posada de tu empresa" "es deducible?"
#   python3 historias/encuesta.py sticker   <salida_dir> "¿La posada" "de tu empresa" "es deducible?"  -> historia_ig.png con hueco para el sticker de encuesta de IG
#   python3 historias/encuesta.py respuesta <salida_dir> SÍ "Línea de por qué 1" "Línea 2" ...
#   python3 historias/encuesta.py faltan    <salida_dir> 7 "para pagar tus impuestos" "de noviembre: jueves 17 de diciembre"
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import sys, os
K=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','kit','assets')
NAVY,WINE,YEL,WHITE=(27,36,64),(128,24,40),(255,210,60),(255,255,255)
W,H=1080,1920
F=lambda s,b='Black': ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{b}.otf',s)

def base():
    im=Image.new('RGB',(W,H)); px=im.load()
    for y in range(H):
        t=y/(H-1); c=tuple(int(NAVY[i]*(1-t)+WINE[i]*t) for i in range(3))
        for x in range(W): px[x,y]=c
    lg=Image.open(os.path.join(K,'logo_blanco.png')).convert('RGBA'); lg.thumbnail((220,110)); im.paste(lg,((W-lg.width)//2,260),lg)
    return im, ImageDraw.Draw(im)

def ctext(d,y,txt,font,fill):
    w=d.textbbox((0,0),txt,font=font)[2]; d.text(((W-w)//2,y),txt,font=font,fill=fill); return y

def fit(d,txt,size,maxw,b='Black'):
    while d.textbbox((0,0),txt,font=F(size,b))[2]>maxw and size>30: size-=2
    return F(size,b)

def pill(im,box,fill,txt,font,tcol):
    sh=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((box[0],box[1]+14,box[2],box[3]+14),60,fill=(0,0,0,90))
    sh=sh.filter(ImageFilter.GaussianBlur(16)); im.paste(sh,(0,0),sh)
    d=ImageDraw.Draw(im); d.rounded_rectangle(box,60,fill=fill)
    bb=d.textbbox((0,0),txt,font=font); tw,th=bb[2]-bb[0],bb[3]-bb[1]
    d.text(((box[0]+box[2]-tw)//2-bb[0],(box[1]+box[3]-th)//2-bb[1]),txt,font=font,fill=tcol)
    return d

modo,out=sys.argv[1],sys.argv[2]; os.makedirs(out,exist_ok=True); a=sys.argv[3:]
im,d=base()
if modo=='pregunta':
    ctext(d,470,'¿ES DEDUCIBLE O NO?',F(64),YEL)
    y=600
    for ln in a:
        ctext(d,y,ln,fit(d,ln,92,960),WHITE); y+=118
    y+=60
    d=pill(im,(140,y,540,y+230),WHITE,'SÍ',F(130),NAVY)
    d=pill(im,(560,y,940,y+230),YEL,'NO',F(130),WINE)
    ctext(d,y+300,'Vota y mira la respuesta',F(46,'SemiBold'),WHITE)
    ctext(d,y+362,'en la siguiente historia 👉'.replace(' 👉','  →'),F(46,'SemiBold'),WHITE)
elif modo=='sticker':
    # Pregunta para Instagram con sticker de encuesta real: deja un hueco para el sticker (lo pone Paco en el cel).
    ctext(d,470,'¿ES DEDUCIBLE O NO?',F(64),YEL)
    y=600
    for ln in a:
        ctext(d,y,ln,fit(d,ln,92,960),WHITE); y+=118
    y+=50
    ctext(d,y,'Vota aquí  ↓',F(50,'SemiBold'),YEL)
    box=(170,y+90,910,y+390)
    for x in range(box[0],box[2],36): d.line((x,box[1],min(x+18,box[2]),box[1]),fill=(255,255,255),width=4); d.line((x,box[3],min(x+18,box[2]),box[3]),fill=(255,255,255),width=4)
    for yy in range(box[1],box[3],36): d.line((box[0],yy,box[0],min(yy+18,box[3])),fill=(255,255,255),width=4); d.line((box[2],yy,box[2],min(yy+18,box[3])),fill=(255,255,255),width=4)
    ctext(d,box[3]+60,'La respuesta, en la siguiente historia  →',F(42,'SemiBold'),WHITE)
elif modo=='respuesta':
    ctext(d,470,'LA RESPUESTA',F(64),YEL)
    d=pill(im,(290,580,790,840),YEL if a[0]!='SÍ' else WHITE,a[0],F(170),NAVY)
    y=930
    for ln in a[1:]:
        ctext(d,y,ln,fit(d,ln,56,960,'SemiBold'),WHITE); y+=76
    y+=60
    ctext(d,y,'¿Dudas con tu caso?',F(60),YEL)
    ctext(d,y+80,'Escríbenos',F(60),YEL)
    ctext(d,1600,'Información general. Para tu caso, escríbenos.',F(30,'Medium'),(230,220,225))
elif modo=='faltan':
    ctext(d,470,'FALTAN',F(90),WHITE)
    n=a[0]
    ctext(d,560,n,F(420),YEL)
    ctext(d,1000,'DÍAS' if n!='1' else 'DÍA',F(110),WHITE)
    y=1170
    for ln in a[1:]:
        ctext(d,y,ln,fit(d,ln,56,960,'SemiBold'),WHITE); y+=76
    ctext(d,y+60,'¿Ya lo tienes listo? Escríbenos',F(48),YEL)
im.save(os.path.join(out,'historia_ig.png' if modo=='sticker' else 'historia.png')); print('ok',out)

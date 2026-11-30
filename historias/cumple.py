# Historia de cumpleaños 1080x1920 (zonas seguras IG: 250 px arriba y abajo)
# Uso: python3 historias/cumple.py <foto> <NOMBRE> <carpeta_salida> [x0,y0,x1,y1 recorte de la foto]
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import random, os
FOTO,NOM,D=sys.argv[1],sys.argv[2],sys.argv[3]; os.makedirs(D,exist_ok=True); K=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','kit','assets')
NAVY,WINE,YEL,CREAM=(27,36,64),(128,24,40),(255,210,60),(247,242,234)
W,H=1080,1920
im=Image.new('RGB',(W,H),(255,255,255)); d=ImageDraw.Draw(im)
# degradado suave navy -> vino abajo
# confeti determinista
rnd=random.Random(30)
for _ in range(140):
    x,y=rnd.randint(0,W),rnd.randint(0,H); w,h=rnd.randint(10,22),rnd.randint(18,34)
    if (130<x<950 and 380<y<1680) or (380<x<700 and 220<y<380): continue
    col=rnd.choice([YEL,NAVY,WINE,(230,190,60)])
    conf=Image.new('RGBA',(w,h),col+(255,)).rotate(rnd.randint(0,180),expand=True)
    im.paste(conf,(x,y),conf)
F=lambda s,b='Black': ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{b}.otf',s)
def ctext(y,txt,font,fill):
    w=d.textbbox((0,0),txt,font=font)[2]; d.text(((W-w)//2,y),txt,font=font,fill=fill)
# logo
lg=Image.open(os.path.join(K,'logo_color.png')).convert('RGBA'); lg.thumbnail((230,130)); im.paste(lg,((W-lg.width)//2,250),lg)
# tarjeta con la ilustración
ph=Image.open(FOTO).convert('RGB')
if len(sys.argv)>4: ph=ph.crop(tuple(int(v) for v in sys.argv[4].split(',')))
cw=640; ch=int(ph.height*cw/ph.width); ch=min(ch,780); ph=ph.resize((cw,int(ph.height*cw/ph.width))).crop((0,0,cw,ch))
m=Image.new('L',(cw,ch),0); ImageDraw.Draw(m).rounded_rectangle((0,0,cw,ch),46,fill=255)
cx,cy=(W-cw)//2,420
sh=Image.new('RGBA',(cw+80,ch+80),(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((40,50,cw+40,ch+50),50,fill=(27,36,64,70)); sh=sh.filter(ImageFilter.GaussianBlur(22))
im.paste(sh,(cx-40,cy-40),sh)
d.rounded_rectangle((cx-10,cy-10,cx+cw+10,cy+ch+10),54,fill=YEL)
im.paste(ph,(cx,cy),m)
d=ImageDraw.Draw(im)
y=cy+ch+50
ctext(y,'¡FELIZ CUMPLEAÑOS,',F(66),NAVY)
nm=NOM.upper()+"!"; fs=170
while d.textbbox((0,0),nm,font=F(fs))[2]>960: fs-=6
ctext(y+70+(170-fs)//2,nm,F(fs),WINE)
ctext(y+270,'Celebramos tu compromiso y todo',F(42,'SemiBold'),NAVY)
ctext(y+324,'lo que aportas al equipo.',F(42,'SemiBold'),NAVY)
ctext(y+392,'— Equipo FRAPÉ',F(34,'Medium'),WINE)
im.save(os.path.join(D,'historia.png')); print(y+400)

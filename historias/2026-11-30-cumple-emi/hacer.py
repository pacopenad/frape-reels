# Historia de cumpleaños 1080x1920 (zonas seguras IG: 250 px arriba y abajo)
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import random, os
D=os.path.dirname(os.path.abspath(__file__)); K=os.path.join(D,'..','..','kit','assets')
NAVY,WINE,YEL,CREAM=(27,36,64),(128,24,40),(255,210,60),(247,242,234)
W,H=1080,1920
im=Image.new('RGB',(W,H),NAVY); d=ImageDraw.Draw(im)
# degradado suave navy -> vino abajo
for y in range(H):
    t=max(0,(y-1100)/820); c=tuple(int(NAVY[i]*(1-t)+WINE[i]*t) for i in range(3)); d.line([(0,y),(W,y)],fill=c)
# confeti determinista
rnd=random.Random(30)
for _ in range(140):
    x,y=rnd.randint(0,W),rnd.randint(0,H); w,h=rnd.randint(10,22),rnd.randint(18,34)
    if (130<x<950 and 380<y<1680) or (380<x<700 and 220<y<380): continue
    col=rnd.choice([YEL,CREAM,(205,45,55),(255,255,255)])
    conf=Image.new('RGBA',(w,h),col+(255,)).rotate(rnd.randint(0,180),expand=True)
    im.paste(conf,(x,y),conf)
F=lambda s,b='Black': ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{b}.otf',s)
def ctext(y,txt,font,fill):
    w=d.textbbox((0,0),txt,font=font)[2]; d.text(((W-w)//2,y),txt,font=font,fill=fill)
# logo
lg=Image.open(os.path.join(K,'logo_blanco.png')).convert('RGBA'); lg.thumbnail((230,130)); im.paste(lg,((W-lg.width)//2,250),lg)
# tarjeta con la ilustración
ph=Image.open(os.path.join(D,'emi_ilustracion.png')).convert('RGB')
cw=640; ch=int(ph.height*cw/ph.width); ch=min(ch,780); ph=ph.resize((cw,int(ph.height*cw/ph.width))).crop((0,0,cw,ch))
m=Image.new('L',(cw,ch),0); ImageDraw.Draw(m).rounded_rectangle((0,0,cw,ch),46,fill=255)
cx,cy=(W-cw)//2,420
sh=Image.new('RGBA',(cw+80,ch+80),(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((40,50,cw+40,ch+50),50,fill=(0,0,0,140)); sh=sh.filter(ImageFilter.GaussianBlur(22))
im.paste(sh,(cx-40,cy-40),sh)
d.rounded_rectangle((cx-10,cy-10,cx+cw+10,cy+ch+10),54,fill=(255,255,255))
im.paste(ph,(cx,cy),m)
d=ImageDraw.Draw(im)
y=cy+ch+50
ctext(y,'¡FELIZ CUMPLEAÑOS,',F(66),CREAM)
ctext(y+70,"EMI!",F(170),YEL)
ctext(y+270,'Gracias por todo lo que haces',F(40,'Medium'),CREAM)
ctext(y+322,'por nuestros clientes.  — Equipo FRAPÉ',F(40,'Medium'),CREAM)
im.save(os.path.join(D,'historia.png')); print(y+400)

# Historia "Nuevo reel" 1080x1920 con la portada del reel (zonas seguras: 250 px arriba y abajo)
# Uso: python3 historias/repost.py reels/<carpeta>/portada.png historias/<fecha>-repost-<slug>
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import sys, os
K=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','kit','assets')
NAVY,WINE,YEL=(27,36,64),(128,24,40),(255,210,60)
W,H=1080,1920
src,out=sys.argv[1],sys.argv[2]; os.makedirs(out,exist_ok=True)
im=Image.new('RGB',(W,H)); px=im.load()
for y in range(H):
    t=y/(H-1); c=tuple(int(NAVY[i]*(1-t)+WINE[i]*t) for i in range(3))
    for x in range(W): px[x,y]=c
d=ImageDraw.Draw(im)
F=lambda s,b='Black': ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{b}.otf',s)
def ctext(y,txt,font,fill):
    w=d.textbbox((0,0),txt,font=font)[2]; d.text(((W-w)//2,y),txt,font=font,fill=fill)
lg=Image.open(os.path.join(K,'logo_blanco.png')).convert('RGBA'); lg.thumbnail((220,110)); im.paste(lg,((W-lg.width)//2,260),lg)
ph=Image.open(src).convert('RGB'); cw=560; ch=int(ph.height*cw/ph.width); ph=ph.resize((cw,ch))
cx,cy=(W-cw)//2,410
sh=Image.new('RGBA',(cw+80,ch+80),(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((40,50,cw+40,ch+50),44,fill=(0,0,0,110)); sh=sh.filter(ImageFilter.GaussianBlur(22))
im.paste(sh,(cx-40,cy-40),sh)
d=ImageDraw.Draw(im)
d.rounded_rectangle((cx-10,cy-10,cx+cw+10,cy+ch+10),46,fill=YEL)
m=Image.new('L',(cw,ch),0); ImageDraw.Draw(m).rounded_rectangle((0,0,cw,ch),38,fill=255)
im.paste(ph,(cx,cy),m)
d=ImageDraw.Draw(im)
y=cy+ch+50
ctext(y,'NUEVO REEL',F(96),YEL)
ctext(y+120,'en nuestro perfil  →',F(52,'SemiBold'),(255,255,255))
im.save(os.path.join(out,'historia.png')); print('ok', y+180)

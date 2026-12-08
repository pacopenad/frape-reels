import subprocess
BG="#801828"; FG="#F7F2EA"
S='fill="none" stroke="%s" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"'%FG
icons={
"equipo": f'<circle cx="420" cy="850" r="80" {S}/><path d="M270 1100 C280 960 470 930 520 990" {S}/><circle cx="640" cy="840" r="95" {S}/><path d="M470 1120 C480 960 800 960 810 1120" {S}/>',
"servicios": f'<path d="M330 820 L540 700 L750 820 Z" {S}/><path d="M360 860 V1060 M460 860 V1060 M620 860 V1060 M720 860 V1060" {S}/><path d="M320 1100 H760" {S}/>',
"buzon-sat": f'<rect x="320" y="760" width="440" height="320" rx="30" {S}/><path d="M330 780 L540 940 L750 780" {S}/>',
"como-trabajamos": f'<rect x="360" y="720" width="360" height="440" rx="30" {S}/><path d="M420 840 l35 35 l60-70 M420 960 l35 35 l60-70 M420 1080 l35 35 l60-70" {S}/><path d="M560 860 H660 M560 980 H660 M560 1100 H660" {S}/>',
"contacto": f'<path d="M540 720 a230 210 0 1 1 -120 390 l-110 40 l40 -100 a230 210 0 0 1 190 -330 Z" {S}/><path d="M460 930 h0 M540 930 h0 M620 930 h0" stroke="{FG}" stroke-width="40" stroke-linecap="round"/>',
}
for k,v in icons.items():
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920"><rect width="1080" height="1920" fill="{BG}"/><circle cx="540" cy="940" r="330" fill="none" stroke="{FG}" stroke-opacity="0.25" stroke-width="6"/>{v}</svg>'
    open(k+".svg","w").write(svg)
    subprocess.run(["rsvg-convert","-o",k+".png",k+".svg"],check=True)

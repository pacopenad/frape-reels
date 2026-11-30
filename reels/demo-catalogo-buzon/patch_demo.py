import re,sys,os
P=sys.argv[1]; C=os.path.join(P,'compositions')
YEL,NAVY,RED='#FFD23C','#1B2440','#CD2D37'
# 1) caption-highlight (catálogo) en amarillo FRAPÉ: barrido detrás de la palabra activa
f=os.path.join(C,'caps.html'); s=open(f).read()
s=re.sub(r'<span id="(c\d+w\d+)">([^<]*)</span>', r'<span id="\1" class="hw"><span id="\1b" class="hb"></span><span id="\1t" class="ht">\2</span></span>', s)
s=s.replace('</style>', '''    .cgi { background: rgba(10,14,30,.55); }
    .hw { position: relative; display: inline-block; padding: 0 6px; }
    .hb { position: absolute; left: -2px; right: -2px; top: 2px; bottom: 0; background: linear-gradient(135deg,#FFD23C 0%,#F5B800 100%); border-radius: 12px; box-shadow: 0 8px 22px rgba(255,210,60,.35); transform: scaleX(0); transform-origin: 0% 50%; opacity: 0; }
    .ht { position: relative; }
  </style>''',1)
# color tweens -> highlight tweens
def on(m):
    i,t=m.group(1),m.group(2)
    return (f'tl.to("#{i}b", {{opacity: 1, scaleX: 1, duration: 0.12, ease: "power2.out"}}, {t});\n'
            f'    tl.to("#{i}t", {{color: "{NAVY}", duration: 0.06}}, {t});\n'
            f'    tl.fromTo("#{i}", {{scale: 1}}, {{scale: 1.08, duration: 0.08, ease: "power2.out", yoyo: true, repeat: 1}}, {t})')
def off(m):
    i,t=m.group(1),m.group(2)
    return (f'tl.to("#{i}b", {{opacity: 0, duration: 0.08, ease: "power2.in"}}, {t});\n'
            f'    tl.set("#{i}b", {{scaleX: 0}}, {t}+0.08);\n'
            f'    tl.to("#{i}t", {{color: "#ffffff", duration: 0.06}}, {t})')
s=re.sub(r'tl\.to\("#(c\d+w\d+)", \{color: "#FFD23C", duration: 0\.04\}, ([\d.]+)\)', on, s)
s=re.sub(r'tl\.to\("#(c\d+w\d+)", \{color: "#ffffff", duration: 0\.04\}, ([\d.]+)\)', off, s)
# ocultar subtítulos mientras corre el contador de la multa
for cid in ('c11','c12'):
    s=s.replace(f'<div id="{cid}" class="clip cg"', f'<div id="{cid}" class="clip cg" style="opacity:0"')
open(f,'w').write(s)

# 2) over.html: flash editorial (catálogo) + contador de multa (count-up del catálogo)
f=os.path.join(C,'over.html'); s=open(f).read()
css='''    #ef { position: absolute; inset: -12%; overflow: hidden; pointer-events: none; }
    #ef .efl { position: absolute; inset: 0; opacity: 0; }
    #ef-wash { background: rgb(255 253 250); }
    #ef-core { inset: -18% !important; background: radial-gradient(ellipse 68% 92% at 37% 47%, #fff 0%, rgb(255 255 255 / 98%) 20%, rgb(255 253 250 / 86%) 45%, rgb(255 210 60 / 32%) 67%, transparent 86%); mix-blend-mode: screen; transform-origin: 38% 48%; }
    #ef-sweep { inset: -28% !important; background: linear-gradient(100deg, transparent 30%, rgb(255 255 255 / 85%) 48%, rgb(255 210 60 / 40%) 56%, transparent 72%); mix-blend-mode: screen; }
    #cu-lbl { top: 380px; font-size: 80px; color: #fff; }
    #cu-num { top: 480px; font-size: 200px; color: '''+YEL+'''; font-variant-numeric: tabular-nums; transform-origin: 50% 58%; }
    #cu-pes { top: 700px; font-size: 90px; color: #fff; }
  </style>'''
s=s.replace('  </style>', css, 1)
html='''
    <div id="cu" class="clip" data-start="17.04" data-duration="3.62" style="position:absolute;inset:0"><div class="scrim sct"></div><div id="cu-lbl" class="bigo">MULTA DE</div><div id="cu-num" class="bigo">$3,850</div><div id="cu-pes" class="bigo">PESOS</div></div>
    <div id="efh" class="clip" data-start="0" data-duration="45.02" style="position:absolute;inset:0;z-index:90"><div id="ef"><div id="ef-wash" class="efl"></div><div id="ef-core" class="efl"></div><div id="ef-sweep" class="efl"></div></div></div>
'''
s=s.replace('  <script>', html+'  <script>',1)
js='''
    // count-up (catálogo): valor = función del tiempo vía setter (seek-safe)
    var cuEl = document.getElementById("cu-num");
    var cuDrv = { _v: 3850 };
    Object.defineProperty(cuDrv, "v", { get: function(){ return this._v; }, set: function(x){ this._v = x; var n = Math.round(x / 10) * 10; if (x >= 11539) n = 11540; cuEl.textContent = "$" + n.toLocaleString("en-US"); } });
    tl.fromTo("#cu-lbl", {opacity: 0, y: 26, filter: "blur(10px)"}, {opacity: 1, y: 0, filter: "blur(0px)", duration: 0.4, ease: "expo.out"}, 17.08);
    tl.fromTo("#cu-num", {opacity: 0, scale: 1.35}, {opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)"}, 17.24);
    tl.set(cuDrv, {v: 3850}, 17.0);
    tl.to(cuDrv, {v: 11540, duration: 1.0, ease: "power2.inOut"}, 18.7);
    tl.to("#cu-num", {color: "'''+RED+'''", duration: 0.5, ease: "none"}, 18.9);
    tl.fromTo("#cu-num", {scale: 1}, {scale: 1.12, duration: 0.12, ease: "power2.out", yoyo: true, repeat: 1}, 19.7);
    tl.fromTo("#cu-pes", {opacity: 0, y: 26}, {opacity: 1, y: 0, duration: 0.35, ease: "expo.out"}, 19.9);
    // editorial-flash-overlay (catálogo) en los cortes clave
    [12.34, 30.14, 36.48].forEach(function(h){
      tl.to("#ef-wash", {opacity: 0.85, duration: 0.04, ease: "power4.in"}, h - 0.04);
      tl.fromTo("#ef-core", {opacity: 0, scale: 0.86, rotation: -5}, {opacity: 1, scale: 1, rotation: -5, duration: 0.05, ease: "power4.in"}, h - 0.05);
      tl.fromTo("#ef-sweep", {opacity: 0, xPercent: -12, rotation: -2}, {opacity: 0.9, xPercent: 8, rotation: -2, duration: 0.04, ease: "power4.in"}, h - 0.04);
      tl.to("#ef-wash", {opacity: 0, duration: 0.18, ease: "power3.out"}, h);
      tl.to("#ef-core", {opacity: 0, scale: 1.18, duration: 0.34, ease: "power2.out"}, h);
      tl.to("#ef-sweep", {opacity: 0, xPercent: 28, duration: 0.3, ease: "power2.out"}, h);
    });
    window.__timelines["over"] = tl;'''
s=s.replace('    window.__timelines["over"] = tl;', js, 1)
open(f,'w').write(s)

# 3) camera-shake (catálogo, perfil corto) en "MULTAR" del gancho
f=os.path.join(C,'s0.html'); s=open(f).read()
import math
kf=[]; 
for k in range(10):
    a=26*math.exp(-k*0.35)
    kf.append('{x:%.1f,y:%.1f,rotation:%.2f,duration:0.035}'%(a*math.sin(k*2.1), a*0.6*math.cos(k*2.9), a*0.03*math.sin(k*1.7)))
kf.append('{x:0,y:0,rotation:0,duration:0.06}')
s=s.replace('    window.__timelines["s0"] = tl;', '    tl.to("#s0-cam", {keyframes: ['+','.join(kf)+']}, 0.80);\n    window.__timelines["s0"] = tl;')
open(f,'w').write(s)
print('ok')

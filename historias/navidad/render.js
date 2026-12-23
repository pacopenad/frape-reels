const { chromium } = require('playwright');
const fs=require('fs'), path=require('path'); const D=__dirname;
const pieces = {
 navidad: {k:'NAVIDAD 2026', t:'Feliz<br>Navidad', m:'Gracias a nuestros clientes y a nuestro equipo por confiar en nosotros un año más. Que esta Navidad la pasen en paz y con los suyos.', f:'Con cariño, la familia FRAPE'},
 anio: {k:'2026 → 2027', t:'Feliz<br>Año Nuevo', m:'Gracias por un 2026 de trabajo juntos. Vamos por un 2027 con tus impuestos y tu contabilidad en orden.', f:'Con cariño, la familia FRAPE'},
};
const sizes = {post:[1080,1350], historia:[1080,1920]};
(async()=>{
 const b=await chromium.launch();
 for (const [slug,c] of Object.entries(pieces)) for (const [kind,[W,H]] of Object.entries(sizes)) {
  const p=await b.newPage({viewport:{width:W,height:H}});
  const s = kind==='post'?1:1.12, top = kind==='post'?120:330;
  const html=`<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:PF;src:url(file://${D}/playfair-display-latin-600-normal.woff2)}
@font-face{font-family:PFI;src:url(file://${D}/playfair-display-latin-500-italic.woff2)}
*{margin:0;box-sizing:border-box}
body{width:${W}px;height:${H}px;background:#F7F2EA;position:relative;overflow:hidden;font-family:Inter,Helvetica,sans-serif;color:#1B2440}
.border{position:absolute;inset:44px;border:2px solid #C9A45C;border-radius:6px}
.border2{position:absolute;inset:58px;border:1px solid rgba(128,24,40,.25);border-radius:4px}
.wrap{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}
.logo{height:${Math.round(105*s)}px}
.kick{margin-top:${Math.round(40*s)}px;font:600 ${Math.round(24*s)}px Inter,Helvetica;letter-spacing:10px;color:#A8843E}
.title{margin-top:${Math.round(34*s)}px;font:500 italic ${Math.round(150*s)}px PFI;line-height:1.02;color:#801828}
.star{margin:${Math.round(40*s)}px auto 0;width:${Math.round(260*s)}px;display:flex;align-items:center;gap:18px}
.star i{flex:1;height:2px;background:#C9A45C}
.star b{width:14px;height:14px;background:#C9A45C;transform:rotate(45deg)}
.msg{margin:${Math.round(44*s)}px auto 0;width:${Math.round(760*s)}px;font:400 ${Math.round(36*s)}px/1.45 PF;color:#3a3a3a}
.firma{margin-top:${Math.round(50*s)}px;font:500 italic ${Math.round(34*s)}px PFI;color:#801828}
</style></head><body><div class="border"></div><div class="border2"></div>
<div class="wrap"><img class="logo" src="file://${D}/logo_color.png"><div class="kick">${c.k}</div>
<div class="title">${c.t}</div><div class="star"><i></i><b></b><i></i></div>
<div class="msg">${c.m}</div><div class="firma">${c.f}</div></div></body></html>`;
  fs.writeFileSync(path.join(D,'_t.html'),html);
  await p.goto('file://'+path.join(D,'_t.html')); await p.waitForTimeout(400);
  await p.screenshot({path:path.join(D,`${slug}_${kind}.png`)}); await p.close();
 }
 await b.close(); fs.unlinkSync(path.join(D,'_t.html'));
})();

const { chromium } = require('playwright'); const fs=require('fs'), path=require('path'); const D=__dirname;
const css=`@font-face{font-family:PF;src:url(file://${D}/playfair-display-latin-600-normal.woff2)}@font-face{font-family:PFI;src:url(file://${D}/playfair-display-latin-500-italic.woff2)}
*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;background:#F7F2EA;font-family:Inter;position:relative;overflow:hidden;color:#1B2440}
.top{position:absolute;top:215px;left:0;right:0;text-align:center}.top img{height:115px}.kick{margin-top:22px;font:500 26px Inter;letter-spacing:8px;color:#801828}
.wrap{position:absolute;top:470px;left:110px;right:110px}
h1{font:600 92px PF;line-height:1.05}h1 i{font:500 italic 92px PFI;color:#801828}
.rule{width:100px;height:3px;background:#C9A45C;margin:40px 0}
p{font:400 40px Inter;line-height:1.4;color:#3a3f52}p b{color:#801828;font-weight:600}
.row{display:flex;gap:28px;align-items:flex-start;margin:0 0 44px}.num{font:600 64px PF;color:#801828;width:70px;flex:none;line-height:1}
.row p{margin-top:6px}.foot{position:absolute;bottom:260px;left:110px;right:110px;font:500 italic 34px PFI;color:#801828}`;
const S={
'buzon-1':`<div class="kick" style="position:absolute;top:520px;left:110px;letter-spacing:6px">BUZÓN TRIBUTARIO</div><div class="wrap" style="top:600px"><h1>¿Ya tienes activo tu <i>buzón</i>?</h1><div class="rule"></div><p>Si no lo tienes activo, desde el <b>1 de enero de 2027</b> la multa va de <b>$3,850 a $11,540</b>.</p><br><p>Tienes hasta el <b>31 de diciembre</b> para activarlo y confirmar tu correo y celular.</p></div><div class="foot">Información general. Para tu caso, escríbenos.</div>`,
'buzon-2':`<div class="kick" style="position:absolute;top:520px;left:110px;letter-spacing:6px">BUZÓN TRIBUTARIO</div><div class="wrap" style="top:600px"><h1>¿No sabes si <i>ya está</i>?</h1><div class="rule"></div><p>Mándanos mensaje con la palabra <b>BUZÓN</b> y te decimos cómo revisarlo.</p><br><p>Si no tienes e.firma o no te acuerdas de tu contraseña, también te ayudamos.</p></div><div class="foot">WhatsApp 33 1439 0125</div>`,
'como-trabajamos':`<div class="wrap" style="top:560px"><h1 style="font-size:80px">Cómo <i style="font-size:80px">trabajamos</i></h1><div class="rule"></div>
<div class="row"><div class="num">1</div><p>Nos escribes y nos cuentas tu caso.</p></div>
<div class="row"><div class="num">2</div><p>Revisamos tu situación fiscal.</p></div>
<div class="row"><div class="num">3</div><p>Te mandamos propuesta y costo.</p></div>
<div class="row"><div class="num">4</div><p>Te acompañamos todo el año.</p></div></div><div class="foot">WhatsApp 33 1439 0125</div>`,
'contacto':`<div class="wrap" style="top:600px"><h1 style="font-size:80px">Hablemos de <i style="font-size:80px">tu caso</i></h1><div class="rule"></div>
<div class="row"><div class="num">✆</div><p><b>WhatsApp</b><br>33 1439 0125</p></div>
<div class="row"><div class="num">⌂</div><p><b>Oficina</b><br>San Bonifacio 443, Guadalajara</p></div>
<div class="row"><div class="num">◎</div><p><b>Web</b><br>frapeconsultores.com</p></div></div><div class="foot">Fiscal · Contabilidad · Nómina · Auditoría · Legal</div>`};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const [k,body] of Object.entries(S)){const kick = k==='contacto'?'CONTACTO':(k==='como-trabajamos'?'CÓMO TRABAJAMOS':'');
const html=`<!doctype html><html><head><meta charset="utf-8"><style>${css}</style></head><body><div class="top"><img src="file://${D}/logo_color.png">${kick?`<div class="kick">${kick}</div>`:''}</div>${body}</body></html>`;
fs.writeFileSync(D+'/_i.html',html);await p.goto('file://'+D+'/_i.html');await p.waitForTimeout(300);
fs.mkdirSync(D+'/../destacadas/historias',{recursive:true});await p.screenshot({path:D+'/../destacadas/historias/'+k+'.png'});}
await b.close();fs.unlinkSync(D+'/_i.html')})();

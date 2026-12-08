const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const D = __dirname;
const people = JSON.parse(fs.readFileSync(path.join(D,'equipo.json')));
const only = process.argv[2];
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({viewport:{width:1080,height:1920}});
  for (const [i, m] of people.entries()) {
    if (only && m.slug !== only) continue;
    const foto = 'file://' + path.join(D,'fotos',m.foto);
    const html = `<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:PF;src:url(file://${D}/playfair-display-latin-600-normal.woff2)}
@font-face{font-family:PFI;src:url(file://${D}/playfair-display-latin-500-italic.woff2)}
*{margin:0;box-sizing:border-box}
body{width:1080px;height:1920px;background:#F7F2EA;font-family:'Inter';position:relative;overflow:hidden}
.top{position:absolute;top:215px;left:0;right:0;text-align:center}
.top img{height:115px}
.kick{margin-top:22px;font:500 26px 'Inter';letter-spacing:8px;color:#801828}
.frame{position:absolute;top:430px;left:150px;width:780px;height:960px;border-radius:390px 390px 28px 28px;overflow:hidden;background:#e9e2d6}
.frame img{width:100%;height:100%;object-fit:cover;object-position:50% 12%}
.name{position:absolute;top:1440px;left:60px;right:60px;text-align:center;font:600 72px PF;color:#1B2440;line-height:1.05}
.rule{position:absolute;top:1550px;left:490px;width:100px;height:3px;background:#C9A45C}
.role{position:absolute;top:1575px;left:60px;right:60px;text-align:center;font:500 italic 40px PFI;color:#801828}
.n{position:absolute;bottom:200px;right:90px;font:500 22px 'Inter';color:#9a948a;letter-spacing:3px}
</style></head><body>
<div class="top"><img src="file://${D}/logo_color.png"><div class="kick">NUESTRO EQUIPO</div></div>
<div class="frame"><img src="${foto}"></div>
<div class="name">${m.nombre}</div><div class="rule"></div><div class="role">${m.puesto}</div>
</body></html>`;
    fs.writeFileSync(path.join(D,'_t.html'), html);
    await p.goto('file://'+path.join(D,'_t.html')); await p.waitForTimeout(300);
    await p.screenshot({path: path.join(D, String(i+1).padStart(2,'0')+'_'+m.slug+'.png')});
  }
  await b.close();
})();

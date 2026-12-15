from playwright.sync_api import sync_playwright

LOGO = '''<svg viewBox="0 0 32 32" width="56" height="56"><rect width="32" height="32" rx="6" fill="#16161e"/><rect x="3" y="3" width="11" height="11" rx="2.5" fill="#e8c87a"/><rect x="18" y="3" width="11" height="11" rx="2.5" fill="none" stroke="#e8c87a" stroke-width="1.5"/><rect x="3" y="18" width="11" height="11" rx="2.5" fill="none" stroke="#e8c87a" stroke-width="1.5"/><rect x="18" y="18" width="11" height="11" rx="2.5" fill="none" stroke="#e8c87a" stroke-width="1.5"/></svg>'''

BASE = '''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;background:#0f0f13;color:#f0ede8;font-family:'Inter',sans-serif;position:relative;overflow:hidden}
.grid{position:absolute;inset:0;background-image:linear-gradient(#ffffff08 1px,transparent 1px),linear-gradient(90deg,#ffffff08 1px,transparent 1px);background-size:60px 60px}
.glow{position:absolute;width:900px;height:900px;border-radius:50%;background:radial-gradient(circle,#e8c87a1f,transparent 65%);right:-380px;top:-380px}
.wrap{position:absolute;inset:0;padding:90px 90px 80px;display:flex;flex-direction:column}
.brand{display:flex;align-items:center;gap:18px;font-size:38px;font-weight:600;letter-spacing:-.5px}
.brand b{color:#e8c87a;font-weight:600}
.eyebrow{margin-top:110px;font-size:26px;letter-spacing:5px;color:#e8c87a;font-weight:600;text-transform:uppercase}
h1{margin-top:28px;font-size:96px;line-height:1.02;font-weight:700;letter-spacing:-3px}
h1 span{color:#e8c87a}
p.lead{margin-top:44px;font-size:38px;line-height:1.38;color:#e0d8cc;font-weight:400}
.foot{margin-top:auto;display:flex;justify-content:space-between;align-items:flex-end;font-size:28px;color:#9a90b4}
.foot .url{color:#e8c87a;font-weight:600}
ul{list-style:none;margin-top:56px}
li{display:flex;gap:28px;align-items:flex-start;font-size:40px;line-height:1.25;padding:22px 0;border-bottom:1px solid #22223a}
li .ck{flex:none;width:46px;height:46px;border-radius:10px;border:3px solid #e8c87a;margin-top:2px;display:flex;align-items:center;justify-content:center;color:#e8c87a;font-size:30px;font-weight:700}
li small{display:block;font-size:28px;color:#9a90b4;margin-top:6px}
.step{display:flex;gap:34px;align-items:flex-start;margin-top:46px}
.num{flex:none;width:92px;height:92px;border-radius:22px;background:#e8c87a;color:#16161e;font-size:50px;font-weight:700;display:flex;align-items:center;justify-content:center}
.step h3{font-size:46px;font-weight:700;letter-spacing:-1px}
.step p{font-size:32px;color:#e0d8cc;margin-top:8px;line-height:1.35}
.badge{margin-top:60px;align-self:flex-start;padding:22px 34px;border:2px solid #7ec47e;border-radius:60px;color:#7ec47e;font-size:30px;font-weight:600}
.sign{font-size:34px;color:#f0ede8;font-weight:600}
.sign small{display:block;font-size:26px;color:#9a90b4;font-weight:400;margin-top:6px}
</style></head><body><div class="grid"></div><div class="glow"></div><div class="wrap">
<div class="brand">''' + LOGO + '''<div>Trim<b>Gest</b></div></div>
{body}
</div></body></html>'''

POSTS = {
"2026-12-17-constructor": '''
<div class="eyebrow">Quién hay detrás</div>
<h1>Soy constructor.<br><span>No programador.</span></h1>
<p class="lead" style="font-size:48px;margin-top:70px">Me cansé de perder tardes enteras con las facturas del trimestre. Así que me hice mi propia herramienta para dejárselo todo listo a mi gestoría.</p>
<div class="foot"><div class="sign">— Llorenç<small>Constructor en Mallorca y creador de TrimGest</small></div><div class="url">trimgest.es</div></div>''',

"2026-12-19-cierre-trimestre": '''
<div class="eyebrow">Cierre del 4º trimestre</div>
<h1 style="font-size:84px">Lo que tu gestoría <span>te va a pedir</span> en enero</h1>
<ul>
<li><div class="ck">✓</div><div>Facturas emitidas<small>Todas las que has hecho a tus clientes</small></div></li>
<li><div class="ck">✓</div><div>Facturas recibidas<small>Proveedores, material, gasoil, subcontratas…</small></div></li>
<li><div class="ck">✓</div><div>Nóminas y seguros sociales<small>Si tienes trabajadores</small></div></li>
<li><div class="ck">✓</div><div>Extractos del banco<small>Para cuadrar cobros y pagos</small></div></li>
</ul>
<div class="foot"><div>El trimestre cierra el 31 de diciembre. Guárdalo 📌</div><div class="url">trimgest.es</div></div>''',

"2026-12-22-asi-funciona": '''
<div class="eyebrow">Así funciona</div>
<h1 style="font-size:80px;margin-bottom:24px">De la factura en PDF<br>a tu gestoría, <span>en 3 pasos</span></h1>
<div class="step"><div class="num">1</div><div><h3>Sube la factura</h3><p>En PDF, desde el móvil o el ordenador.</p></div></div>
<div class="step"><div class="num">2</div><div><h3>La IA lee los datos</h3><p>Proveedor, fecha, base, IVA y total. Sin teclear nada.</p></div></div>
<div class="step"><div class="num">3</div><div><h3>Un clic y listo</h3><p>PDF y Excel del trimestre preparados para tu gestoría.</p></div></div>
<div class="badge">Gratis hasta 10 documentos por trimestre · Sin tarjeta</div>
<div class="foot"><div></div><div class="url">trimgest.es</div></div>''',
}

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1080, "height": 1350})
    for name, body in POSTS.items():
        pg.set_content(BASE.replace("{body}", body))
        pg.wait_for_timeout(200)
        pg.screenshot(path=f"{name}.png")
        print("ok", name)
    b.close()

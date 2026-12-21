src = open('/home/claude/trimgest-instagram/plantilla/render.py').read()
exec(src.split('POSTS = {')[0])
BASE2 = BASE.replace('</style>', '''.cnt{position:absolute;top:104px;right:90px;font-size:28px;color:#9a90b4;font-weight:600}
.eyebrow{margin-top:auto!important} p.lead{font-size:46px!important;line-height:1.4!important}
.mod{display:flex;gap:30px;align-items:center;padding:26px 0;border-bottom:1px solid #22223a}
.mod b{flex:none;width:150px;height:96px;border-radius:20px;background:#e8c87a;color:#16161e;font-size:46px;font-weight:700;display:flex;align-items:center;justify-content:center}
.mod div{font-size:42px;line-height:1.2;font-weight:600}
.mod div small{display:block;font-size:30px;color:#9a90b4;font-weight:400;margin-top:6px}
.note{margin-top:40px;font-size:30px;line-height:1.4;color:#9a90b4}
.big{flex:none;width:130px;height:130px;border-radius:28px;background:#e8c87a;color:#16161e;font-size:72px;font-weight:700;display:flex;align-items:center;justify-content:center;margin-bottom:46px}
.tree{margin-top:50px;font-size:42px;line-height:1.6;color:#e0d8cc;font-family:'Inter',sans-serif}
.tree .f{color:#e8c87a;font-weight:600}
.code{margin-top:50px;padding:34px 38px;border:2px solid #7ec47e;border-radius:22px;color:#7ec47e;font-size:38px;font-weight:600;letter-spacing:-.5px}
</style>''')

FOOT = '<div class="foot"><div></div><div class="url">trimgest.es</div></div>'
FOOT_SIGN = '<div class="foot"><div class="sign">— Llorenç<small>Constructor en Mallorca y creador de TrimGest</small></div><div class="url">trimgest.es</div></div>'

def c(i, n): return f'<div class="cnt">{i}/{n}</div>'

POSTS = {}

# --- Lunes 21: modelos de enero (consejo fiscal) ---
P = []
P.append(c(1,4) + '''<div class="eyebrow">Calendario fiscal</div>
<h1 style="font-size:112px">Enero no es solo cuesta. <span>Es mes de modelos.</span></h1>
<p class="lead" style="margin-top:60px">Lo que vence del 4º trimestre y del año. Desliza 👉</p>''' + FOOT)
P.append(c(2,4) + '''<div class="eyebrow">Hasta el 20 de enero</div>
<h1 style="font-size:88px">Retenciones del <span>4º trimestre</span></h1>
<div style="margin-top:50px">
<div class="mod"><b>111</b><div>Retenciones<small>De trabajadores y profesionales</small></div></div>
<div class="mod"><b>115</b><div>Alquiler del local<small>Si pagas alquiler de un local u oficina</small></div></div>
</div>''' + FOOT)
P.append(c(3,4) + '''<div class="eyebrow">Hasta el 1 de febrero</div>
<h1 style="font-size:88px">IVA, IRPF y <span>resúmenes</span></h1>
<div style="margin-top:36px">
<div class="mod"><b>303</b><div>IVA del 4º trimestre</div></div>
<div class="mod"><b>390</b><div>Resumen anual de IVA</div></div>
<div class="mod"><b>130</b><div>Pago fraccionado IRPF<small>Estimación directa (131 en módulos)</small></div></div>
<div class="mod"><b>190</b><div>Resumen anual de retenciones<small>Y el 180 si pagas alquiler</small></div></div>
</div>
<p class="note">Fuente: calendario del contribuyente 2027, Agencia Tributaria.</p>''' + FOOT)
P.append(c(4,4) + '''<div class="eyebrow">Lo importante</div>
<h1 style="font-size:96px">No todos te tocan. <span>Las facturas, sí.</span></h1>
<p class="lead">Depende de tu actividad: confírmalo con tu gestoría. Y si domicilias el pago, el plazo acaba antes. Guárdalo 📌</p>''' + FOOT)
POSTS['2026-12-21-modelos-enero'] = P

# --- Miércoles 23: conciliación bancaria (función) ---
P = []
P.append(c(1,5) + '''<div class="eyebrow">Así funciona</div>
<h1 style="font-size:116px">¿Qué está cobrado y <span>qué falta?</span></h1>
<p class="lead" style="margin-top:60px">La conciliación bancaria de TrimGest, en 3 pasos 👉</p>''' + FOOT)
for i, (t, p) in enumerate([
    ('Sube el extracto <span>del banco</span>', 'En CSV, con fecha, concepto e importe. Lo descargas desde tu banca online.'),
    ('Se cruza con <span>tus facturas</span>', 'TrimGest busca cada movimiento por importe y fecha cercana, y lo marca como conciliado.'),
    ('Repasas lo que <span>no cuadra</span>', 'Lo que queda pendiente lo asignas a mano. También pagos a medias: ves cuánto falta por cobrar o pagar.'),
], start=1):
    P.append(c(i+1,5) + f'''<div class="big" style="margin-top:auto">{i}</div>
<div class="eyebrow" style="margin-top:0!important">Paso {i}</div>
<h1 style="font-size:100px">{t}</h1>
<p class="lead">{p}</p>''' + FOOT)
P.append(c(5,5) + '''<div class="eyebrow">Resultado</div>
<h1 style="font-size:104px">Menos <span>"¿y esto de qué era?"</span></h1>
<p class="lead">El banco y las facturas cuadrados antes de mandárselo a la gestoría.</p>
<div class="badge">Incluida en el plan Estándar · 20 €/mes</div>''' + FOOT)
POSTS['2026-12-23-conciliacion-bancaria'] = P

# --- Jueves 24: Nochebuena (historia de Llorenç) ---
P = []
P.append(c(1,4) + '''<div class="eyebrow">24 de diciembre</div>
<h1 style="font-size:150px">Hoy la obra <span>para.</span></h1>
<p class="lead" style="margin-top:60px">Y las facturas, también. Desliza 👉</p>''' + FOOT)
P.append(c(2,4) + '''<div class="eyebrow">Este año</div>
<h1 style="font-size:100px">Obras, clientes, presupuestos… <span>y papeleo</span></h1>
<p class="lead">Como cualquier autónomo: el trabajo de verdad de día, y los papeles cuando se puede.</p>''' + FOOT)
P.append(c(3,4) + '''<div class="eyebrow">Lo que le pido al 2027</div>
<ul style="margin-top:40px">
<li style="font-size:50px"><div class="ck">✓</div><div>Clientes que paguen a tiempo</div></li>
<li style="font-size:50px"><div class="ck">✓</div><div>Proveedores que manden la factura bien hecha</div></li>
<li style="font-size:50px"><div class="ck">✓</div><div>Menos noches con la carpeta encima de la mesa</div></li>
</ul>''' + FOOT)
P.append(c(4,4) + '''<div class="eyebrow">Feliz Nochebuena</div>
<h1 style="font-size:100px">A todos los que <span>habéis currado</span> todo el año</h1>
<p class="lead">¿Y tú, qué le pides al 2027? Te leo en comentarios 👇</p>''' + FOOT_SIGN)
POSTS['2026-12-24-nochebuena'] = P

# --- Viernes 25: ordenar facturas para 2027 (consejo) ---
P = []
P.append(c(1,5) + '''<div class="eyebrow">Para empezar 2027</div>
<h1 style="font-size:120px">Ordena tus facturas <span>de una vez</span></h1>
<p class="lead" style="margin-top:60px">Un sistema sencillo, en 3 pasos. Desliza 👉</p>''' + FOOT)
P.append(c(2,5) + '''<div class="big" style="margin-top:auto">1</div>
<div class="eyebrow" style="margin-top:0!important">Paso 1</div>
<h1 style="font-size:96px">Una carpeta por <span>trimestre</span></h1>
<div class="tree"><span class="f">📁 2027</span><br>&nbsp;&nbsp;&nbsp;&nbsp;📁 1T · enero a marzo<br>&nbsp;&nbsp;&nbsp;&nbsp;📁 2T · abril a junio<br>&nbsp;&nbsp;&nbsp;&nbsp;📁 3T · julio a septiembre<br>&nbsp;&nbsp;&nbsp;&nbsp;📁 4T · octubre a diciembre</div>''' + FOOT)
P.append(c(3,5) + '''<div class="big" style="margin-top:auto">2</div>
<div class="eyebrow" style="margin-top:0!important">Paso 2</div>
<h1 style="font-size:96px">Separa <span>emitidas</span> y <span>recibidas</span></h1>
<p class="lead">Dentro de cada trimestre: las que cobras a tus clientes en una carpeta y las que pagas a proveedores en otra.</p>''' + FOOT)
P.append(c(4,5) + '''<div class="big" style="margin-top:auto">3</div>
<div class="eyebrow" style="margin-top:0!important">Paso 3</div>
<h1 style="font-size:96px">Nombra cada archivo <span>igual</span></h1>
<div class="code">2027-01-15_Proveedor_242,00.pdf</div>
<p class="lead">Fecha primero: así se ordenan solas y encuentras cualquiera en segundos.</p>''' + FOOT)
P.append(c(5,5) + '''<div class="eyebrow">Guárdalo 📌</div>
<h1 style="font-size:100px">Empieza el <span>1 de enero</span> y no lo sueltes</h1>
<p class="lead">Y si prefieres no hacerlo a mano, en TrimGest subes el PDF y queda en su trimestre. Prueba gratis en trimgest.es</p>''' + FOOT)
POSTS['2026-12-25-ordenar-facturas'] = P

import os, sys
from playwright.sync_api import sync_playwright
from PIL import Image
root = '/home/claude/trimgest-instagram/posts'
sheets = '/tmp/claude-0/-home-claude/13125a7b-29bb-5959-9bc2-709e7071baac/scratchpad'
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1350})
    for name, slides in POSTS.items():
        d = f'{root}/{name}'; os.makedirs(d, exist_ok=True)
        for i, body in enumerate(slides, 1):
            pg.set_content(BASE2.replace("{body}", body)); pg.wait_for_timeout(250)
            # comprobar desbordamiento
            ov = pg.evaluate("() => { const w=document.querySelector('.wrap'); return w.scrollHeight > w.clientHeight + 1 }")
            if ov: print('OVERFLOW', name, i)
            pg.screenshot(path=f'{d}/{i}.png')
        n = len(slides)
        sh = Image.new('RGB', (n*550, 675), 'white')
        for i in range(n): sh.paste(Image.open(f'{d}/{i+1}.png').convert('RGB').resize((540, 675)), (i*550, 0))
        sh.save(f'{sheets}/{name}.jpg', quality=85); print('ok', name, n)
    b.close()

src = open('/home/claude/trimgest-instagram/plantilla/render.py').read()
exec(src.split('POSTS = {')[0])
BASE2 = BASE.replace('</style>', '.cnt{position:absolute;top:104px;right:90px;font-size:28px;color:#9a90b4;font-weight:600} .eyebrow{margin-top:auto!important} p.lead{font-size:46px!important;line-height:1.4!important}</style>')
S = [
'''<div class="cnt">1/4</div>
<div class="eyebrow">Domingo por la noche</div>
<h1 style="font-size:120px">Lo que nadie ve de <span>una reforma</span></h1>
<p class="lead" style="font-size:44px;margin-top:60px">Desliza 👉</p>
<div class="foot"><div></div><div class="url">trimgest.es</div></div>''',
'''<div class="cnt">2/4</div>
<div class="eyebrow">De día</div>
<h1 style="font-size:100px">Obra, clientes y <span>proveedores</span></h1>
<p class="lead">Levantarse temprano, coordinar al equipo, resolver imprevistos, pedir material, atender al cliente que quiere cambiar el azulejo.</p>
<div class="foot"><div></div><div class="url">trimgest.es</div></div>''',
'''<div class="cnt">3/4</div>
<div class="eyebrow">De noche</div>
<h1 style="font-size:100px">Facturas, albaranes y <span>presupuestos</span></h1>
<p class="lead">Cuando los demás descansan, toca buscar papeles en la furgoneta y cuadrar el trimestre. Eso no sale en ninguna foto de "antes y después".</p>
<div class="foot"><div></div><div class="url">trimgest.es</div></div>''',
'''<div class="cnt">4/4</div>
<div class="eyebrow">Por eso lo hice</div>
<h1 style="font-size:98px">Que el papeleo me robe <span>minutos</span>, no noches</h1>
<p class="lead">Soy constructor en Mallorca y me hice TrimGest para eso. Si te suena esta historia, pruébalo gratis.</p>
<div class="foot"><div class="sign">— Llorenç</div><div class="url">trimgest.es</div></div>''',
]
import os
from playwright.sync_api import sync_playwright
d='/home/claude/trimgest-instagram/posts/2026-12-20-lo-que-no-se-ve'; os.makedirs(d, exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1080,"height":1350})
    for i,body in enumerate(S,1):
        pg.set_content(BASE2.replace("{body}", body)); pg.wait_for_timeout(200); pg.screenshot(path=f'{d}/{i}.png')
    b.close()
from PIL import Image
sh=Image.new('RGB',(4*540+30,675),'white')
for i in range(4): sh.paste(Image.open(f'{d}/{i+1}.png').convert('RGB').resize((540,675)),(i*550,0))
sh.save('/home/claude/ig/domingo_hoja.jpg',quality=85); print('ok')

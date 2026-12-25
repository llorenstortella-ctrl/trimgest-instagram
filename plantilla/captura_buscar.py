"""Graba en la COPIA LOCAL (nunca trimgest.es): filtro Proveedores → buscar «gasolinera» → Ver PDF. Manifiesto con toques y pasos."""
import json, os, shutil, base64, subprocess
from playwright.sync_api import sync_playwright
S = '/tmp/claude-0/-home-claude/13125a7b-29bb-5959-9bc2-709e7071baac/scratchpad'
OUT = S + '/buscar_frames'; shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT)
VW, VH, DPR = 390, 760, 2.4
man = []; n = [0]; PASO = ['Buscar por proveedor']
subprocess.check_call(['pdftoppm', '-png', '-r', '110', '-singlefile', S + '/pdfs/gasolinera.pdf', S + '/gasolinera_pdf'])
pdf_b64 = base64.b64encode(open(S + '/gasolinera_pdf.png', 'rb').read()).decode()

with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(viewport={'width': VW, 'height': VH}, device_scale_factor=DPR, is_mobile=True, has_touch=True, storage_state=S + '/estado_buscar.json')
    ctx.add_init_script("window.gtag=function(){}; window.dataLayer=[];")
    bloq = []; ctx.route(lambda u: 'trimgest.es' in u, lambda r: (bloq.append(r.request.url), r.abort()))
    pg = ctx.new_page()
    def shot(hold, tap=None, sfx=None):
        n[0] += 1; f = f'{n[0]:03d}.jpg'; pg.screenshot(path=f'{OUT}/{f}', type='jpeg', quality=88)
        man.append({'img': f, 'hold': hold, 'tap': tap, 'overlay': None, 'sfx': sfx, 'paso': PASO[0]})
    def centro(sel):
        bb = pg.locator(sel).first.bounding_box(); return [bb['x'] + bb['width'] / 2, bb['y'] + bb['height'] / 2]
    def scroll_a(y_dest, pasos=8):
        y0 = pg.evaluate('window.scrollY')
        for k in range(1, pasos + 1):
            pg.evaluate(f'window.scrollTo(0, {y0 + (y_dest - y0) * k / pasos})'); pg.wait_for_timeout(30); shot(.05)
    pg.goto('http://localhost:3999/app'); pg.wait_for_timeout(1500)
    if pg.locator('text=Saltar introducción').count(): pg.click('text=Saltar introducción'); pg.wait_for_timeout(700)
    if pg.locator('#btnSubirProv').is_visible(): pg.click('button.btn-subir'); pg.wait_for_timeout(400)   # cerrar el panel de subida
    pg.evaluate('window.scrollTo(0,0)'); pg.wait_for_timeout(300)
    shot(1.0)
    shot(.4, tap=centro('button:has-text("Proveedores") >> nth=0'), sfx='pop')
    pg.click('button:has-text("Proveedores") >> nth=0'); pg.wait_for_timeout(400); shot(.5)
    yb = pg.evaluate("document.getElementById('buscadorDoc').getBoundingClientRect().top + window.scrollY")
    scroll_a(max(0, yb - 140))
    shot(.35, tap=centro('#buscadorDoc'), sfx='pop')
    q = 'gasolinera'
    for k in range(1, len(q) + 1):
        pg.fill('#buscadorDoc', q[:k]); pg.dispatch_event('#buscadorDoc', 'input'); pg.wait_for_timeout(60); shot(.07, sfx='tic')
    pg.wait_for_timeout(200); shot(1.0, sfx='ding')
    yc = pg.evaluate("[...document.querySelectorAll('button.btn-accion')].find(b=>b.textContent.includes('Ver PDF')).getBoundingClientRect().top + window.scrollY")
    scroll_a(max(0, yc - 420), 6); shot(.8)
    shot(.45, tap=centro('button.btn-accion:has-text("Ver PDF") >> nth=0'), sfx='pop')
    pg.click('button.btn-accion:has-text("Ver PDF") >> nth=0'); pg.wait_for_timeout(500)
    # el visor del móvil muestra el PDF; aquí lo pintamos con la imagen real del PDF de ejemplo
    pg.evaluate("b64 => { const f=document.getElementById('pdf-viewer-iframe'); f.removeAttribute('src'); f.srcdoc = `<body style='margin:0;background:#525659;display:flex;justify-content:center;padding:14px 0'><img src='data:image/png;base64,${b64}' style='width:94%;box-shadow:0 4px 14px #0008'></body>`; }", pdf_b64)
    pg.wait_for_timeout(600); shot(2.6, sfx='whoosh')
    print('bloqueadas', bloq)
    b.close()
json.dump({'vw': VW, 'vh': VH, 'dpr': DPR, 'frames': man}, open(OUT + '/manifiesto.json', 'w'), ensure_ascii=False, indent=0)
print(len(man), 'capturas', round(sum(f['hold'] for f in man), 2), 's')

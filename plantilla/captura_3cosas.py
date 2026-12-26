"""Graba en la COPIA LOCAL (nunca trimgest.es) tres funciones poco conocidas:
1) Resumen: IVA de cada trimestre calculado solo  2) Estado de pago de cada factura  3) Enlace para la gestoría con contraseña."""
import json, os, shutil
from playwright.sync_api import sync_playwright
S = '/tmp/claude-0/-home-claude/13125a7b-29bb-5959-9bc2-709e7071baac/scratchpad'
OUT = S + '/tres_frames'; shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT)
VW, VH, DPR = 390, 760, 2.4
man = []; n = [0]; PASO = ['']

with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(viewport={'width': VW, 'height': VH}, device_scale_factor=DPR, is_mobile=True, has_touch=True, storage_state=S + '/estado_buscar.json')
    ctx.add_init_script("window.gtag=function(){}; window.dataLayer=[];")
    bloq = []; ctx.route(lambda u: 'trimgest.es' in u, lambda r: (bloq.append(r.request.url), r.abort()))
    pg = ctx.new_page()
    pg.on('dialog', lambda d: d.accept())
    def shot(hold, tap=None, sfx=None):
        n[0] += 1; f = f'{n[0]:03d}.jpg'; pg.screenshot(path=f'{OUT}/{f}', type='jpeg', quality=88)
        man.append({'img': f, 'hold': hold, 'tap': tap, 'overlay': None, 'sfx': sfx, 'paso': PASO[0]})
    def centro(sel):
        bb = pg.locator(sel).first.bounding_box(); return [bb['x'] + bb['width'] / 2, bb['y'] + bb['height'] / 2]
    def scroll_a(y_dest, pasos=7):
        y0 = pg.evaluate('window.scrollY')
        for k in range(1, pasos + 1):
            pg.evaluate(f'window.scrollTo(0, {y0 + (y_dest - y0) * k / pasos})'); pg.wait_for_timeout(30); shot(.045)
    def sin_popup(): pg.evaluate("var p=document.getElementById('popup-ep'); if(p) p.remove();")

    pg.goto('http://localhost:3999/app'); pg.wait_for_timeout(1500)
    if pg.locator('text=Saltar introducción').count(): pg.click('text=Saltar introducción'); pg.wait_for_timeout(700)
    if pg.locator('#btnSubirProv').is_visible(): pg.click('button.btn-subir'); pg.wait_for_timeout(400)
    sin_popup(); pg.evaluate('window.scrollTo(0,0)'); pg.wait_for_timeout(300)

    # ---------- 1. IVA del trimestre ----------
    PASO[0] = '1 · Tu IVA, calculado'
    shot(.35)
    shot(.35, tap=centro('#nav-resumen'), sfx='pop')
    pg.click('#nav-resumen'); pg.wait_for_timeout(900); shot(1.3, sfx='ding')
    ya = pg.evaluate("[...document.querySelectorAll('div')].find(d=>d.textContent.trim()==='Resumen anual').getBoundingClientRect().top + window.scrollY")
    scroll_a(max(0, ya - 200)); shot(1.6, sfx='chime')

    # ---------- 2. Cómo pagaste cada factura ----------
    PASO[0] = '2 · Cómo la pagaste'
    pg.evaluate('window.scrollTo(0,0)'); pg.wait_for_timeout(200)
    shot(.3, tap=centro('#nav-facturas'), sfx='pop')
    pg.click('#nav-facturas'); pg.wait_for_timeout(1200)
    if pg.locator('button.btn-subir').count() and pg.locator('#btnSubirProv').is_visible(): pg.click('button.btn-subir'); pg.wait_for_timeout(300)
    if pg.locator('#popup-ep').count():
        shot(1.1, sfx='ding')
        shot(.35, tap=centro('#popup-ep button'), sfx='pop'); sin_popup(); pg.wait_for_timeout(200)
    yb = pg.evaluate("document.querySelector('.factura-badge.badge-sinpagar').getBoundingClientRect().top + window.scrollY")
    Y2 = max(0, yb - 300); scroll_a(Y2); shot(.4)
    for k in range(4):
        sel = '.factura-card >> nth=0 >> .factura-badge[onclick]'
        shot(.3, tap=centro(sel), sfx='pop')
        pg.click(sel); pg.wait_for_timeout(700); sin_popup()
        pg.evaluate(f'window.scrollTo(0,{Y2})'); pg.wait_for_timeout(150)
        shot(.35 if k < 3 else 1.3, sfx=None if k < 3 else 'ding')

    # ---------- 3. Enlace para la gestoría ----------
    PASO[0] = '3 · Enlace a tu gestoría'
    yc = pg.evaluate("[...document.querySelectorAll('button')].find(b=>b.textContent.includes('con gestoría')).getBoundingClientRect().top + window.scrollY")
    scroll_a(max(0, yc - 380), 6); shot(.4)
    shot(.4, tap=centro('button:has-text("con gestoría") >> nth=0'), sfx='pop')
    pg.click('button:has-text("con gestoría") >> nth=0'); pg.wait_for_timeout(500); shot(.9, sfx='whoosh')
    shot(.3, tap=centro('#compartirPass'), sfx='pop')
    pw = 'gestoria2027'
    for k in range(1, len(pw) + 1):
        pg.fill('#compartirPass', pw[:k]); pg.wait_for_timeout(30); shot(.06, sfx='tic')
    shot(.4)
    shot(.4, tap=centro('#btnTrim'), sfx='pop')
    pg.click('#btnTrim'); pg.wait_for_timeout(900)
    shot(2.4, sfx='chime')
    print('bloqueadas', bloq)
    b.close()
json.dump({'vw': VW, 'vh': VH, 'dpr': DPR, 'frames': man}, open(OUT + '/manifiesto.json', 'w'), ensure_ascii=False, indent=0)
print(len(man), 'capturas', round(sum(f['hold'] for f in man), 2), 's')

"""NOTA: se ejecuta contra una COPIA LOCAL de la web (en el clon temporal, API apuntando a sí misma y la IA sustituida por una respuesta de ejemplo), nunca contra trimgest.es: las peticiones a trimgest.es se bloquean.
"""
"""Graba el alta real en la copia local de TrimGest (sin tocar producción): capturas por paso + manifiesto con toques."""
import json, os, shutil
from playwright.sync_api import sync_playwright
S = '/tmp/claude-0/-home-claude/13125a7b-29bb-5959-9bc2-709e7071baac/scratchpad'
OUT = S + '/alta_frames'; shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT)
VW, VH, DPR = 390, 760, 2.4
man = []; n = [0]; PASO = ['1 · Crear la cuenta']

with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(viewport={'width': VW, 'height': VH}, device_scale_factor=DPR, is_mobile=True, has_touch=True)
    ctx.add_init_script("window.gtag=function(){}; window.dataLayer=[];")
    bloq = []; ctx.route(lambda u: 'trimgest.es' in u, lambda r: (bloq.append(r.request.url), r.abort()))
    pg = ctx.new_page(); dlg = []
    pg.on('dialog', lambda d: (dlg.append(d.message), d.accept()))

    def shot(hold, tap=None, overlay=None, sfx=None):
        n[0] += 1; f = f'{n[0]:03d}.jpg'; pg.screenshot(path=f'{OUT}/{f}', type='jpeg', quality=88)
        man.append({'img': f, 'hold': hold, 'tap': tap, 'overlay': overlay, 'sfx': sfx, 'paso': PASO[0]}); return f
    def centro(sel):
        bb = pg.locator(sel).first.bounding_box(); return [bb['x'] + bb['width'] / 2, bb['y'] + bb['height'] / 2]
    def escribir(sel, txt, per=.06):
        shot(.35, tap=centro(sel), sfx='pop'); pg.click(sel)
        for ch in txt:
            pg.type(sel, ch); shot(per, sfx='tic')

    # 1. portada de la web
    pg.goto('http://localhost:3999/'); pg.wait_for_timeout(700)
    shot(1.3); shot(.45, tap=centro('a.btn-primary >> nth=0'), sfx='pop')
    pg.click('a.btn-primary >> nth=0'); pg.wait_for_timeout(700)
    # 2. crear cuenta
    shot(.4)
    escribir('#regEmpresa', 'Reformas Ejemplo')
    escribir('#regEmail', 'hola@reformasejemplo.es', .05)
    escribir('#regPassword', 'Demo2027!')
    escribir('#regPassword2', 'Demo2027!')
    shot(.45, tap=centro('button.auth-btn:has-text("Crear cuenta")'), sfx='pop')
    pg.click('button.auth-btn:has-text("Crear cuenta")'); pg.wait_for_timeout(900)
    man[-1]['after_alert'] = True
    # el aviso nativo se pinta encima de la última captura del formulario
    PASO[0] = '2 · Verificar el email'
    man.append(dict(man[-1], paso=PASO[0], hold=1.9, tap=None, overlay={'tipo': 'alert', 'texto': dlg[0] if dlg else ''}, sfx='chime'))
    # 3. email de verificación y enlace
    shot(1.5, overlay={'tipo': 'notif', 'titulo': 'TrimGest', 'texto': 'Verifica tu cuenta de TrimGest'}, sfx='chime')
    man[-1]['tap_overlay'] = True
    tok = json.load(open(S + '/tgrun/backend/data/usuarios.json'))[0]['ver_token']
    pg.goto('http://localhost:3999/usuarios/verificar?token=' + tok); pg.wait_for_timeout(500)
    shot(1.4, sfx='ding'); shot(.45, tap=centro('a:has-text("Entrar a la app")'), sfx='pop')
    pg.goto('http://localhost:3999/app'); pg.wait_for_timeout(600)
    # 4. entrar
    PASO[0] = '3 · Entrar'
    shot(.3)
    escribir('#loginEmail', 'hola@reformasejemplo.es', .045)
    escribir('#loginPassword', 'Demo2027!', .05)
    shot(.4, tap=centro('button.auth-btn:has-text("Entrar")'), sfx='pop')
    pg.click('button.auth-btn:has-text("Entrar")'); pg.wait_for_timeout(1500)
    # 5. bienvenida (3 pasos)
    PASO[0] = 'Bienvenida'
    for i in range(3):
        btn = '#onboardingOverlay button >> nth=0'
        if pg.locator(btn).count() == 0: break
        shot(1.15, sfx='chime' if i == 0 else None); shot(.4, tap=centro(btn), sfx='pop')
        pg.click(btn); pg.wait_for_timeout(700)
    # 6. subir la primera factura
    PASO[0] = '4 · Subir la primera factura'
    if not pg.locator('#btnSubirProv').is_visible():
        shot(.4, tap=centro('button.btn-subir'), sfx='pop'); pg.click('button.btn-subir'); pg.wait_for_timeout(500)
    shot(.9); shot(.45, tap=centro('#btnSubirProv'), sfx='pop')
    with pg.expect_file_chooser() as fc:
        pg.click('#btnSubirProv')
    fc.value.set_files(S + '/factura_ejemplo.pdf')
    pg.wait_for_timeout(250); shot(.5, sfx='whoosh')
    pg.wait_for_timeout(2500); shot(1.3, sfx='ding')
    loc = pg.locator('text=Materiales Sol').first
    y0 = pg.evaluate('window.scrollY'); bb = loc.bounding_box(); dest = max(0, y0 + bb['y'] - 230)
    for k in range(1, 9):
        pg.evaluate(f'window.scrollTo(0, {y0 + (dest - y0) * k / 8})'); pg.wait_for_timeout(40); shot(.05)
    pg.wait_for_timeout(300); shot(2.6)
    print('dialogos', dlg, 'bloqueadas', bloq)
    b.close()

json.dump({'vw': VW, 'vh': VH, 'dpr': DPR, 'frames': man}, open(OUT + '/manifiesto.json', 'w'), ensure_ascii=False, indent=0)
print(len(man), 'capturas', sum(f['hold'] for f in man), 's')

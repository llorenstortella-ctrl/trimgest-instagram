"""Graba en la COPIA LOCAL (nunca trimgest.es) la importación por email:
app → + Subir → Importar por email (panel real con la dirección) → Copiar → [reenvío desde el correo: pantalla genérica dibujada]
→ el email entra por la ruta real /resend/inbound de la copia local → la factura aparece en la app → email de resumen (contenido real)."""
import json, os, shutil, base64, urllib.request, html
from playwright.sync_api import sync_playwright
S = '/tmp/claude-0/-home-claude/13125a7b-29bb-5959-9bc2-709e7071baac/scratchpad'
OUT = S + '/email_frames'; shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT)
VW, VH, DPR = 390, 760, 2.4
man = []; n = [0]; PASO = ['1 · Copia tu dirección']
U = json.load(open(S + '/tgrun/backend/data/usuarios.json'))[0]
DIR = f"facturas+{U['empresaId']}@trimgest.es"
PDF = S + '/pdfs/materiales.pdf'

CORREO = '''<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>
body{margin:0;font-family:-apple-system,'Inter',sans-serif;background:#fff;color:#111}
.bar{display:flex;justify-content:space-between;align-items:center;padding:14px 16px;border-bottom:1px solid #e5e5ea;font-size:17px}
.bar b{font-size:17px} .env{color:#0a7aff;font-weight:600} .env.on{color:#fff;background:#0a7aff;border-radius:14px;padding:4px 12px}
.f{padding:12px 16px;border-bottom:1px solid #e5e5ea;font-size:15px;color:#8e8e93} .f span{color:#111}
.adj{margin:16px;border:1px solid #e5e5ea;border-radius:12px;padding:12px;display:flex;gap:10px;align-items:center;font-size:14px}
.pdf{background:#e5352b;color:#fff;font-weight:700;border-radius:6px;padding:6px 7px;font-size:11px}
.q{margin:16px;color:#8e8e93;font-size:14px;line-height:1.5;border-left:3px solid #e5e5ea;padding-left:10px}
</style></head><body>
<div class="bar"><span style="color:#0a7aff">Cancelar</span><b>Reenviar</b><span class="env" id="env">Enviar</span></div>
<div class="f">Para: <span id="para"></span></div>
<div class="f">Asunto: <span>Fwd: Factura F-1021 · Materiales Sol</span></div>
<div class="adj"><span class="pdf">PDF</span><div><div style="font-weight:600">materiales-sol-F-1021.pdf</div><div style="color:#8e8e93">32 KB</div></div></div>
<div class="q">---------- Mensaje reenviado ----------<br>De: Materiales Sol<br>Asunto: Factura F-1021<br><br>Buenos días, le adjuntamos la factura de octubre.<br>Un saludo.</div>
</body></html>'''

with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(viewport={'width': VW, 'height': VH}, device_scale_factor=DPR, is_mobile=True, has_touch=True, storage_state=S + '/estado_buscar.json')
    ctx.grant_permissions(['clipboard-read', 'clipboard-write'], origin='http://localhost:3999')
    ctx.add_init_script("window.gtag=function(){}; window.dataLayer=[];")
    bloq = []; ctx.route(lambda u: 'trimgest.es' in u, lambda r: (bloq.append(r.request.url), r.abort()))
    pg = ctx.new_page()
    def shot(hold, tap=None, sfx=None, page=None, overlay=None):
        n[0] += 1; f = f'{n[0]:03d}.jpg'; (page or pg).screenshot(path=f'{OUT}/{f}', type='jpeg', quality=88)
        man.append({'img': f, 'hold': hold, 'tap': tap, 'overlay': overlay, 'sfx': sfx, 'paso': PASO[0]})
    def centro(sel, page=None):
        bb = (page or pg).locator(sel).first.bounding_box(); return [bb['x'] + bb['width'] / 2, bb['y'] + bb['height'] / 2]
    pg.goto('http://localhost:3999/app'); pg.wait_for_timeout(1500)
    if pg.locator('text=Saltar introducción').count(): pg.click('text=Saltar introducción'); pg.wait_for_timeout(700)
    if pg.locator('#btnSubirProv').is_visible(): pg.click('button.btn-subir'); pg.wait_for_timeout(400)
    pg.evaluate('window.scrollTo(0,0)'); pg.wait_for_timeout(300)
    antes = pg.locator('.stat-count').first.inner_text()
    # 1. panel real «Importar por email»
    shot(.8); shot(.4, tap=centro('button.btn-subir'), sfx='pop')
    pg.click('button.btn-subir'); pg.wait_for_timeout(500)
    pg.locator('#btnImportEmail').scroll_into_view_if_needed(); pg.wait_for_timeout(200)
    shot(.6); shot(.4, tap=centro('#btnImportEmail'), sfx='pop')
    pg.click('#btnImportEmail'); pg.wait_for_timeout(500)
    shot(1.6, sfx='chime')
    copiar = '#modalEmailImport button:has-text("Copiar") >> nth=0'
    shot(.4, tap=centro(copiar), sfx='pop'); pg.click(copiar); pg.wait_for_timeout(400); shot(1.1, sfx='ding')
    # 2. reenvío desde el correo (app de correo genérica, dibujada)
    PASO[0] = '2 · Reenvía la factura'
    mail = ctx.new_page(); mail.set_content(CORREO); mail.wait_for_timeout(200)
    shot(.5, page=mail)
    mail.evaluate("document.getElementById('para').textContent=''")
    for k in range(0, len(DIR) + 1, 3):
        mail.evaluate(f"document.getElementById('para').textContent={json.dumps(DIR[:k])}"); shot(.04, page=mail, sfx='tic' if k % 6 == 0 else None)
    mail.evaluate(f"document.getElementById('para').textContent={json.dumps(DIR)}"); shot(.8, page=mail)
    shot(.4, tap=centro('#env', mail), sfx='pop', page=mail)
    mail.evaluate("document.getElementById('env').classList.add('on')"); shot(.5, page=mail, sfx='whoosh')
    # el email llega a la ruta real de la copia local
    body = json.dumps({'to': DIR, 'from': U['email'], 'attachments': [{'filename': 'materiales-sol-F-1021.pdf', 'content': base64.b64encode(open(PDF, 'rb').read()).decode()}]}).encode()
    urllib.request.urlopen(urllib.request.Request('http://localhost:3999/resend/inbound', data=body, headers={'Content-Type': 'application/json'})).read()
    import glob as _g, time as _t
    fj = _g.glob(S + '/tgrun/backend/data/empresas/*/facturas.json')[0]
    for _ in range(60):
        if any(x['nombre'] == 'Materiales Sol' for x in json.load(open(fj))): break
        _t.sleep(.5)
    else: raise SystemExit('la factura del email no ha entrado')
    # 3. la factura aparece en la app
    PASO[0] = '3 · Ya está en TrimGest'
    pg.reload(); pg.wait_for_timeout(1500)
    if pg.locator('text=Saltar introducción').count(): pg.click('text=Saltar introducción'); pg.wait_for_timeout(600)
    if pg.locator('#btnSubirProv').is_visible(): pg.click('button.btn-subir'); pg.wait_for_timeout(400)
    pg.evaluate('window.scrollTo(0,0)'); pg.wait_for_timeout(300)
    despues = pg.locator('.stat-count').first.inner_text()
    shot(1.4, sfx='ding')
    loc = pg.locator('text=Materiales Sol').first
    y0 = pg.evaluate('window.scrollY'); bb = loc.bounding_box(); dest = max(0, y0 + bb['y'] - 200)
    for k in range(1, 9):
        pg.evaluate(f'window.scrollTo(0, {y0 + (dest - y0) * k / 8})'); pg.wait_for_timeout(30); shot(.05)
    pg.wait_for_timeout(300); shot(2.0)
    # 4. email de resumen (contenido real del código de TrimGest, en una app de correo genérica)
    PASO[0] = '4 · Te llega el resumen'
    resumen = ('<h2>TrimGest — Importacion por email</h2><p>Hemos procesado tu email con 1 archivo(s):</p><ul>'
               '<li>✅ <b>materiales-sol-F-1021.pdf</b> — procesado correctamente</li></ul><p><a href="#">Ver en TrimGest</a></p>')
    bandeja = f'''<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>
    body{{margin:0;font-family:-apple-system,'Inter',sans-serif;color:#111}} .h{{padding:16px;border-bottom:1px solid #e5e5ea}}
    .s{{font-size:19px;font-weight:700;line-height:1.3}} .d{{color:#8e8e93;font-size:14px;margin-top:6px}} .c{{padding:8px 16px;font-size:15px;line-height:1.5}}
    </style></head><body><div class="h"><div class="s">TrimGest — 1 facturas de proveedor importadas correctamente</div>
    <div class="d">TrimGest &lt;no-reply@trimgest.es&gt; · ahora</div></div><div class="c">{resumen}</div></body></html>'''
    mail.set_content(bandeja); mail.wait_for_timeout(200); shot(2.2, page=mail, sfx='chime')
    print('contador proveedores:', antes, '->', despues, '| bloqueadas', bloq)
    b.close()
json.dump({'vw': VW, 'vh': VH, 'dpr': DPR, 'frames': man}, open(OUT + '/manifiesto.json', 'w'), ensure_ascii=False, indent=0)
print(len(man), 'capturas', round(sum(f['hold'] for f in man), 2), 's')

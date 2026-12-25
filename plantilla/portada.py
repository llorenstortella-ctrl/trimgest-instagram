"""Portada corporativa para un reel (1080x1920, JPG). El texto va en el centro para que también se vea en la cuadrícula del perfil (recorte 3:4).
Uso: python3 portada.py salida.jpg "Etiqueta" "Línea 1|Línea 2|…" "palabra(s) en dorado"
"""
import sys
from playwright.sync_api import sync_playwright

src = open('/home/claude/trimgest-instagram/plantilla/render.py').read()
LOGO = src.split("LOGO = '''")[1].split("'''")[0].replace('width="56" height="56"', 'width="150" height="150"')

def portada(out, etiqueta, titulo, dorado=''):
    lineas = titulo.split('|')
    h = '<br>'.join(lineas)
    for d in [x for x in dorado.split('|') if x]:
        h = h.replace(d, f'<span>{d}</span>', 1)
    html = f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;background:#0f0f13;color:#f0ede8;font-family:'Inter',sans-serif;position:relative;overflow:hidden}}
.grid{{position:absolute;inset:0;background-image:linear-gradient(#ffffff08 1px,transparent 1px),linear-gradient(90deg,#ffffff08 1px,transparent 1px);background-size:60px 60px}}
.glow{{position:absolute;width:1200px;height:1200px;border-radius:50%;background:radial-gradient(circle,#e8c87a26,transparent 65%);right:-460px;top:-300px}}
.glow2{{position:absolute;width:900px;height:900px;border-radius:50%;background:radial-gradient(circle,#7ec47e14,transparent 65%);left:-380px;bottom:-200px}}
.box{{position:absolute;left:90px;right:90px;top:240px;bottom:240px;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center}}
.et{{font-size:34px;letter-spacing:7px;color:#e8c87a;font-weight:700;text-transform:uppercase;margin-top:50px}}
h1{{font-size:90px;line-height:1.05;font-weight:800;letter-spacing:-3.5px;margin-top:30px}}
h1 span{{color:#e8c87a}}
.url{{margin-top:70px;padding:22px 48px;border:3px solid #e8c87a;border-radius:70px;color:#e8c87a;font-size:42px;font-weight:700}}
</style></head><body><div class="grid"></div><div class="glow"></div><div class="glow2"></div>
<div class="box">{LOGO}<div class="et">{etiqueta}</div><h1>{h}</h1><div class="url">trimgest.es</div></div></body></html>'''
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1920})
        pg.set_content(html); pg.wait_for_timeout(300); pg.screenshot(path=out, type='jpeg', quality=90); b.close()

if __name__ == '__main__':
    portada(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else '')

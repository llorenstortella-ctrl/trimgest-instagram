"""Reel de prueba: de la factura en PDF a los datos, animado. 1080x1920, 30 fps.
Uso: python3 reel_prueba.py frames 2.0 6.5 ...   -> capturas sueltas para revisar
     python3 reel_prueba.py video salida.mp4      -> render completo
"""
import sys, subprocess, os
from playwright.sync_api import sync_playwright

src = open('/home/claude/trimgest-instagram/plantilla/render.py').read()
LOGO = src.split("LOGO = '''")[1].split("'''")[0]

DUR = 20.5
import json
STARTS = [0.4, 3.5, 10.9, 16.7]
LINEAS = [
 ['¿Aún tecleas las facturas a mano?'],
 ['Sube la factura en PDF', 'y la IA saca proveedor, fecha,', 'base, IVA y total.'],
 ['Al cerrar el trimestre, un clic', 'y tienes el PDF y el Excel', 'para tu gestoría.'],
 ['Pruébalo gratis en trimgest.es'],
]
def _subs():
    out = []
    for k, trozos in enumerate(LINEAS):
        d = float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'/home/claude/voces/lineas/davefx_{k+1}.wav']))
        tot = sum(len(x) for x in trozos); t0 = STARTS[k]
        for x in trozos:
            t1 = t0 + d * len(x) / tot; out.append([round(t0,2), round(t1+0.15,2), x]); t0 = t1
    return json.dumps(out, ensure_ascii=False)
SUBS = _subs()
FPS = 30

HTML = '''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;background:#0f0f13;color:#f0ede8;font-family:'Inter',sans-serif;position:relative;overflow:hidden}
.grid{position:absolute;inset:0;background-image:linear-gradient(#ffffff08 1px,transparent 1px),linear-gradient(90deg,#ffffff08 1px,transparent 1px);background-size:60px 60px}
.glow{position:absolute;width:1100px;height:1100px;border-radius:50%;background:radial-gradient(circle,#e8c87a1f,transparent 65%);right:-420px;top:-420px}
.brand{position:absolute;top:150px;left:90px;display:flex;align-items:center;gap:18px;font-size:40px;font-weight:600}
.brand b{color:#e8c87a;font-weight:600}
.url{position:absolute;bottom:230px;right:90px;color:#e8c87a;font-weight:600;font-size:32px}
.sc{position:absolute;left:90px;right:90px;top:0;bottom:330px;display:flex;flex-direction:column;justify-content:center;opacity:0}
.eyebrow{font-size:30px;letter-spacing:6px;color:#e8c87a;font-weight:600;text-transform:uppercase}
h1{font-size:118px;line-height:1.03;font-weight:700;letter-spacing:-3.5px;margin-top:30px}
h1 span{color:#e8c87a} h1 .w{color:#f0ede8} h1 .w span{color:#e8c87a}
.w{display:inline-block;opacity:0}
.lead{font-size:48px;line-height:1.4;color:#e0d8cc;margin-top:50px}
.doc{position:relative;width:900px;height:430px;border-radius:30px;background:#f3efe7;color:#2a2a33;padding:50px 56px;overflow:hidden;box-shadow:0 30px 80px #0008}
.doc .tag{position:absolute;top:44px;right:50px;background:#c8463c;color:#fff;font-weight:700;font-size:30px;padding:10px 22px;border-radius:12px}
.doc .t{font-size:44px;font-weight:700}
.doc .ln{height:20px;border-radius:10px;background:#d9d3c7;margin-top:26px}
.doc .tot{position:absolute;bottom:50px;right:56px;font-size:44px;font-weight:700}
.scan{position:absolute;left:0;right:0;height:120px;background:linear-gradient(180deg,transparent,#e8c87a88,transparent);top:-120px}
.fields{margin-top:30px}
.f{display:flex;justify-content:space-between;align-items:center;padding:20px 0;border-bottom:2px solid #22223a;font-size:44px;opacity:0}
.f .k{color:#9a90b4}
.f .v{font-weight:700;display:flex;align-items:center;gap:24px}
.f .ck{width:54px;height:54px;border-radius:14px;background:#7ec47e;color:#0f0f13;font-size:36px;display:flex;align-items:center;justify-content:center}
.files{display:flex;gap:40px;margin-top:70px}
.file{flex:1;border:3px solid #e8c87a;border-radius:30px;padding:50px 40px;text-align:center;opacity:0}
.file .ic{font-size:110px}
.file .n{font-size:46px;font-weight:700;margin-top:18px}
.file .s{font-size:32px;color:#9a90b4;margin-top:8px}
.badge{margin-top:70px;align-self:flex-start;padding:26px 40px;border:3px solid #7ec47e;border-radius:70px;color:#7ec47e;font-size:40px;font-weight:600;opacity:0}
.big{font-size:150px}
.sub{position:absolute;left:90px;right:90px;bottom:330px;text-align:center;font-size:42px;line-height:1.3;font-weight:600;color:#fff;background:#000000b0;border-radius:18px;padding:18px 26px}
</style></head><body><div class="grid"></div><div class="glow"></div>
<div class="brand">LOGO<div>Trim<b>Gest</b></div></div>

<div class="sc" id="s1">
  <div class="eyebrow">Fin de trimestre</div>
  <h1><span class="w">¿Aún</span> <span class="w">tecleas</span> <span class="w">las</span> <span class="w">facturas</span> <span class="w"><span>a mano?</span></span></h1>
</div>

<div class="sc" id="s2">
  <div class="eyebrow" style="margin-bottom:40px">Subes el PDF…</div>
  <div class="doc" id="doc"><div class="tag">PDF</div><div class="t">FACTURA</div>
    <div class="ln" style="width:55%"></div><div class="ln" style="width:40%"></div><div class="ln" style="width:70%;margin-top:50px"></div><div class="ln" style="width:62%"></div>
    <div class="tot">Total 242,00 €</div><div class="scan" id="scan"></div></div>
  <div class="eyebrow" style="margin-top:56px" id="e2">…y la IA saca los datos</div>
  <div class="fields">
    <div class="f"><span class="k">Proveedor</span><span class="v">Materiales Ejemplo<span class="ck">✓</span></span></div>
    <div class="f"><span class="k">Fecha</span><span class="v">15/01/2027<span class="ck">✓</span></span></div>
    <div class="f"><span class="k">Base</span><span class="v">200,00 €<span class="ck">✓</span></span></div>
    <div class="f"><span class="k">IVA 21 %</span><span class="v">42,00 €<span class="ck">✓</span></span></div>
    <div class="f"><span class="k">Total</span><span class="v">242,00 €<span class="ck">✓</span></span></div>
  </div>
</div>

<div class="sc" id="s3">
  <div class="eyebrow">Al cerrar el trimestre</div>
  <h1 style="font-size:110px">Un clic y <span>listo para tu gestoría</span></h1>
  <div class="files">
    <div class="file"><div class="ic">📄</div><div class="n">PDF</div><div class="s">del trimestre</div></div>
    <div class="file"><div class="ic">📊</div><div class="n">Excel</div><div class="s">del trimestre</div></div>
  </div>
</div>

<div class="sc" id="s4">
  <div class="eyebrow">Pruébalo</div>
  <h1 style="font-size:130px">Gratis en <span>trimgest.es</span></h1>
  <p class="lead">10 subidas por trimestre, sin tarjeta.</p>
  <div class="badge" id="b4">Hecho por un constructor de Mallorca</div>
</div>
<div class="sub" id="sub"></div>
<div class="url">trimgest.es</div>
<script>
const cl=(x)=>Math.max(0,Math.min(1,x));
const ease=(x)=>{x=cl(x);return 1-Math.pow(1-x,3)};
const $=(s)=>document.querySelector(s), $$=(s)=>[...document.querySelectorAll(s)];
// escena visible entre a y b con entrada/salida de 0.4 s
function scene(el,t,a,b){const i=ease((t-a)/0.4), o=ease((b-t)/0.4); const v=Math.min(i,o);
  el.style.opacity=v; el.style.transform=`translateY(${(1-i)*60 - (1-o)*60}px)`;}
function pop(el,t,a){const p=ease((t-a)/0.45); el.style.opacity=p; el.style.transform=`translateY(${(1-p)*40}px) scale(${0.94+0.06*p})`;}
window.set=function(t){
  scene($('#s1'),t,0,3.2);
  $$('#s1 .w').forEach((w,i)=>pop(w,t,0.3+i*0.35));
  scene($('#s2'),t,3.2,10.6);
  pop($('#doc'),t,3.3);
  const sp=cl((t-4.2)/1.4); $('#scan').style.top=(-120+sp*560)+'px'; $('#scan').style.opacity=(sp>0&&sp<1)?1:0;
  pop($('#e2'),t,5.6);
  $$('#s2 .f').forEach((f,i)=>pop(f,t,6.4+i*0.7));
  scene($('#s3'),t,10.6,16.4);
  $$('#s3 .file').forEach((f,i)=>pop(f,t,12.6+i*0.5));
  scene($('#s4'),t,16.4,DUR+1);
  pop($('#b4'),t,17.6);
  let txt=''; for(const [a,b,x] of SUBS){ if(t>=a&&t<b) txt=x; }
  const el=$('#sub'); el.textContent=txt; el.style.opacity=txt?1:0;
};
const SUBS=__SUBS__;
const DUR=__DUR__;
</script></body></html>'''.replace('LOGO', LOGO).replace('__DUR__', str(DUR)).replace('__SUBS__', SUBS)

def page(p):
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1920})
    pg.set_content(HTML); pg.wait_for_timeout(400)
    return b, pg

if __name__ == '__main__':
    mode = sys.argv[1]
    with sync_playwright() as p:
        b, pg = page(p)
        if mode == 'frames':
            out = '/tmp/claude-0/-home-claude/13125a7b-29bb-5959-9bc2-709e7071baac/scratchpad'
            for t in sys.argv[2:]:
                pg.evaluate(f'set({t})'); pg.screenshot(path=f'{out}/reelvoz_{t}.jpg', type='jpeg', quality=85)
        else:
            dst = sys.argv[2]; tmp = dst[:-4] + '.tmp.mp4'
            ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'mjpeg', '-i', '-',
                                   '-i', '/home/claude/voces/locucion.wav',
                                   '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-t', str(DUR), '-movflags', '+faststart', tmp],
                                  stdin=subprocess.PIPE)
            for i in range(int(DUR * FPS)):
                pg.evaluate(f'set({i / FPS})')
                ff.stdin.write(pg.screenshot(type='jpeg', quality=92))
            ff.stdin.close()
            if ff.wait() == 0: os.replace(tmp, dst); print('ok', dst)
        b.close()

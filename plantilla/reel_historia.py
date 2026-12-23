"""Reel de historia (estilo storytelling viral), sin voz ni subtítulos. 1080x1920, 30 fps.
Cada escena es un <div class="sc" data-a="inicio" data-b="fin">; dentro, cualquier elemento con
data-in="segundos" aparece con animación (data-fx = pop | left | right | drop | stamp).
Las palabras de un titular con class="ww" entran una a una.
Uso: python3 reel_historia.py frames 1.5 7 ...  |  python3 reel_historia.py video salida.mp4
"""
import sys, subprocess, os
from playwright.sync_api import sync_playwright

src = open('/home/claude/trimgest-instagram/plantilla/render.py').read()
LOGO = src.split("LOGO = '''")[1].split("'''")[0]
LOGO_BIG = LOGO.replace('width="56" height="56"', 'width="200" height="200"')
DUR = 26.0
FPS = 30

ESCENAS = f'''
<div class="sc" data-a="0" data-b="3.1">
  <div class="pov" data-in="0.15" data-fx="pop">POV:</div>
  <h1 class="ww">eres constructor y son las <span>23:00</span> de un domingo</h1>
  <div class="clock" data-in="1.6" data-fx="pop"><div class="hh"></div><div class="mm" id="mm"></div><div class="dot"></div></div>
</div>

<div class="sc" data-a="3.1" data-b="5.8">
  <h1 data-in="3.3" data-fx="left">La obra ha ido bien.</h1>
  <h1 data-in="4.3" data-fx="left"><span>El cliente, contento.</span></h1>
  <div class="emo" data-in="4.9" data-fx="stamp">👍</div>
</div>

<div class="sc" data-a="5.8" data-b="8.7">
  <h1 class="ww">Pero en la mesa <span>te espera…</span></h1>
  <div class="folder" data-in="6.9" data-fx="drop">📁</div>
  <div class="papers">
    <div class="paper" data-in="7.4" data-fx="drop" style="transform:rotate(-8deg)"></div>
    <div class="paper" data-in="7.6" data-fx="drop" style="left:120px"></div>
    <div class="paper" data-in="7.8" data-fx="drop" style="left:240px"></div>
  </div>
</div>

<div class="sc" data-a="8.7" data-b="12.2">
  <div class="chip" data-in="8.9" data-fx="left"><b>🚐</b>Albaranes en la furgoneta</div>
  <div class="chip" data-in="9.7" data-fx="right"><b>🧾</b>Tickets arrugados</div>
  <div class="chip" data-in="10.5" data-fx="left"><b>📧</b>Un PDF perdido en el correo</div>
</div>

<div class="sc" data-a="12.2" data-b="14.9">
  <h1 class="ww">Y la gestoría lo quiere todo…</h1>
  <div class="stamp" data-in="13.6" data-fx="stamp">PARA AYER</div>
</div>

<div class="sc" data-a="14.9" data-b="17.4">
  <div class="pov" data-in="15.0" data-fx="pop">Así que…</div>
  <h1 class="ww">me hice mi propia <span>herramienta</span></h1>
  <div class="emo" data-in="16.4" data-fx="stamp">🛠️</div>
</div>

<div class="sc" data-a="17.4" data-b="20.6">
  <h1 class="ww" style="font-size:96px">Ahora subo la factura y la IA <span>saca los datos</span></h1>
  <div class="rows">
    <div class="row" data-in="18.6" data-fx="left"><span>Proveedor</span><b>✓</b></div>
    <div class="row" data-in="18.9" data-fx="left"><span>Base e IVA</span><b>✓</b></div>
    <div class="row" data-in="19.2" data-fx="left"><span>Total</span><b>✓</b></div>
  </div>
</div>

<div class="sc" data-a="20.6" data-b="24.0">
  <h1 class="ww">Y el domingo por la noche vuelve a ser <span>domingo.</span></h1>
  <div class="emo" data-in="22.9" data-fx="stamp">🛋️</div>
</div>

<div class="sc" data-a="24.0" data-b="99" style="align-items:center;text-align:center">
  <div data-in="24.1" data-fx="stamp">{LOGO_BIG}</div>
  <h1 data-in="24.5" data-fx="pop" style="font-size:120px;margin-top:40px">trim<span>gest.es</span></h1>
  <div class="badge" data-in="25.0" data-fx="pop">Hecho por un constructor de Mallorca</div>
</div>
'''

HTML = '''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;background:#0f0f13;color:#f0ede8;font-family:'Inter',sans-serif;position:relative;overflow:hidden}
.grid{position:absolute;inset:0;background-image:linear-gradient(#ffffff08 1px,transparent 1px),linear-gradient(90deg,#ffffff08 1px,transparent 1px);background-size:60px 60px}
.glow{position:absolute;width:1100px;height:1100px;border-radius:50%;background:radial-gradient(circle,#e8c87a1f,transparent 65%);right:-420px;top:-420px}
.brand{position:absolute;top:150px;left:90px;display:flex;align-items:center;gap:18px;font-size:40px;font-weight:600}
.brand b{color:#e8c87a;font-weight:600}
.sc{position:absolute;left:90px;right:90px;top:0;bottom:200px;display:flex;flex-direction:column;justify-content:center;opacity:0}
h1{font-size:112px;line-height:1.04;font-weight:700;letter-spacing:-3.5px;margin-top:20px}
h1 .w{color:#f0ede8} h1 span:not(.w), h1 span:not(.w) .w{color:#e8c87a}
.w{display:inline-block;opacity:0}
.pov{font-size:64px;font-weight:700;color:#e8c87a;letter-spacing:-1px}
.emo{font-size:200px;margin-top:60px}
.clock{position:relative;width:260px;height:260px;border-radius:50%;border:12px solid #e8c87a;margin-top:80px}
.clock .hh,.clock .mm{position:absolute;left:50%;bottom:50%;background:#f0ede8;border-radius:8px;transform-origin:50% 100%}
.clock .hh{width:16px;height:70px;margin-left:-8px;transform:rotate(330deg)}
.clock .mm{width:10px;height:100px;margin-left:-5px}
.clock .dot{position:absolute;left:50%;top:50%;width:30px;height:30px;margin:-15px;border-radius:50%;background:#e8c87a}
.folder{font-size:260px;margin-top:50px}
.papers{position:relative;height:200px;margin-top:-90px;margin-left:30px}
.paper{position:absolute;top:0;width:180px;height:220px;background:#f3efe7;border-radius:14px;box-shadow:0 12px 30px #0008}
.chip{display:flex;align-items:center;gap:34px;background:#1a1a24;border:2px solid #2e2e44;border-radius:34px;padding:44px 46px;font-size:56px;font-weight:600;margin:24px 0}
.chip b{font-size:90px}
.stamp{align-self:flex-start;margin-top:70px;border:10px solid #e0574a;color:#e0574a;font-size:120px;font-weight:800;padding:20px 50px;border-radius:24px;letter-spacing:4px}
.rows{margin-top:60px}
.row{display:flex;justify-content:space-between;align-items:center;padding:28px 0;border-bottom:2px solid #22223a;font-size:56px}
.row b{width:76px;height:76px;border-radius:18px;background:#7ec47e;color:#0f0f13;display:flex;align-items:center;justify-content:center;font-size:48px}
.badge{margin-top:60px;padding:26px 44px;border:3px solid #7ec47e;border-radius:70px;color:#7ec47e;font-size:40px;font-weight:600}
</style></head><body><div class="grid"></div><div class="glow"></div>
<div class="brand">LOGO<div>Trim<b>Gest</b></div></div>
ESCENAS
<script>
const cl=(x)=>Math.max(0,Math.min(1,x));
const ease=(x)=>{x=cl(x);return 1-Math.pow(1-x,3)};
const back=(x)=>{x=cl(x);const c=1.9;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const $$=(s,r=document)=>[...r.querySelectorAll(s)];
// partir titulares .ww en palabras con su tiempo
$$('.sc').forEach(sc=>{ const a=parseFloat(sc.dataset.a); let k=0;
  $$('h1.ww',sc).forEach(h=>{ const walk=(n)=>{ [...n.childNodes].forEach(c=>{
      if(c.nodeType===3){ const frag=document.createDocumentFragment();
        c.textContent.split(/(\\s+)/).forEach(p=>{ if(!p) return; if(/^\\s+$/.test(p)){frag.appendChild(document.createTextNode(p));return;}
          const s=document.createElement('span'); s.className='w'; s.textContent=p; s.dataset.in=(a+0.25+k*0.2).toFixed(2); s.dataset.fx='word'; k++; frag.appendChild(s);});
        c.replaceWith(frag);
      } else walk(c); }); }; walk(h); }); });
function fx(el,t){ const a=parseFloat(el.dataset.in), f=el.dataset.fx||'pop'; const p=ease((t-a)/0.4), b=back((t-a)/0.45);
  if(!('base' in el.dataset)) el.dataset.base = el.style.transform || ''; const base = el.dataset.base; let tr='';
  if(f==='word'){ tr=`translateY(${(1-p)*50}px)`; el.style.opacity=p; }
  else if(f==='left'){ tr=`translateX(${(1-p)*-160}px)`; el.style.opacity=p; }
  else if(f==='right'){ tr=`translateX(${(1-p)*160}px)`; el.style.opacity=p; }
  else if(f==='drop'){ tr=`translateY(${(1-b)*-500}px)`; el.style.opacity=cl((t-a)/0.15); }
  else if(f==='stamp'){ const s=t<a?0:b; tr=`scale(${0.2+0.8*s}) rotate(${(1-s)*-14}deg)`; el.style.opacity=cl((t-a)/0.12); }
  else { tr=`translateY(${(1-p)*40}px) scale(${0.94+0.06*p})`; el.style.opacity=p; }
  el.style.transform = tr + ' ' + base; }
window.set=function(t){
  $$('.sc').forEach(sc=>{ const a=parseFloat(sc.dataset.a), b=parseFloat(sc.dataset.b);
    const i=ease((t-a)/0.25), o=ease((b-t)/0.25); sc.style.opacity=Math.min(i,o);
    sc.style.transform=`translateY(${(1-i)*40}px) scale(${1-(1-o)*0.06})`;
    if(t>a-0.5 && t<b+0.5) $$('[data-in]',sc).forEach(el=>fx(el,t)); });
  const mm=document.getElementById('mm'); if(mm) mm.style.transform=`rotate(${t*120}deg)`;
};
</script></body></html>'''.replace('LOGO', LOGO, 1).replace('ESCENAS', ESCENAS)

if __name__ == '__main__':
    mode = sys.argv[1]
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1920})
        pg.set_content(HTML); pg.wait_for_timeout(500)
        if mode == 'frames':
            out = '/tmp/claude-0/-home-claude/13125a7b-29bb-5959-9bc2-709e7071baac/scratchpad'
            os.makedirs(out, exist_ok=True)
            for t in sys.argv[2:]:
                pg.evaluate(f'set({t})'); pg.screenshot(path=f'{out}/hist_{t}.jpg', type='jpeg', quality=85)
        else:
            dst = sys.argv[2]; tmp = dst[:-4] + '.tmp.mp4'
            ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'mjpeg', '-i', '-',
                                   '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo', '-shortest',
                                   '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-movflags', '+faststart', tmp],
                                  stdin=subprocess.PIPE)
            for i in range(int(DUR * FPS)):
                pg.evaluate(f'set({i / FPS})')
                ff.stdin.write(pg.screenshot(type='jpeg', quality=92))
            ff.stdin.close()
            if ff.wait() == 0: os.replace(tmp, dst); print('ok', dst)
        b.close()

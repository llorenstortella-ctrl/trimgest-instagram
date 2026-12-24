"""Reel: ordena tus facturas para 2027 (consejo). Con música y efectos, sin voz.
Uso: python3 reel_ordenar.py frames 2 5 ...  |  python3 reel_ordenar.py video salida.mp4"""
import sys
sys.path.insert(0, '/home/claude/trimgest-instagram/plantilla')
from reel_motor import render, LOGO_BIG

DUR = 24.0

CSS = '''
.big{font-size:220px;margin-top:40px}
.tree{margin-top:60px;font-size:58px;line-height:1.55;font-weight:600}
.tree .r{display:flex;align-items:center;gap:26px}
.tree .r.sub{padding-left:90px;color:#e0d8cc;font-weight:500}
.tree .r.sub2{padding-left:180px;color:#9a90b4;font-weight:500;font-size:48px}
.cols{display:flex;gap:30px;margin-top:70px}
.col{flex:1;border:3px solid #2e2e44;border-radius:30px;padding:40px 30px;text-align:center}
.col .ic{font-size:110px}
.col b{display:block;font-size:52px;margin-top:14px}
.col small{display:block;font-size:34px;color:#9a90b4;margin-top:8px}
.col.e{border-color:#7ec47e} .col.e b{color:#7ec47e}
.col.r{border-color:#e8c87a} .col.r b{color:#e8c87a}
.fn{margin-top:70px;background:#16161e;border:3px solid #7ec47e;border-radius:26px;padding:40px 36px;font-size:46px;font-weight:700;color:#7ec47e;letter-spacing:-.5px;min-height:136px}
.fn .cur{display:inline-block;width:6px;height:50px;background:#7ec47e;vertical-align:middle;margin-left:4px}
.lst{margin-top:50px}
.lst .it{background:#16161e;border-radius:20px;padding:24px 30px;margin:14px 0;font-size:38px;color:#e0d8cc;font-weight:500}
.cta{align-items:center;text-align:center}
'''

ESCENAS = f'''
<div class="sc" data-a="0" data-b="3.3">
  <div class="pov" data-in="0.15" data-fx="pop">Propósito para 2027</div>
  <h1 class="ww">que sí vas a <span>cumplir:</span></h1>
  <div class="big" data-in="1.9" data-fx="stamp">🗂️</div>
</div>

<div class="sc" data-a="3.3" data-b="8.6">
  <div class="pov" data-in="3.4" data-fx="pop">Paso 1</div>
  <h1 class="ww" style="font-size:100px">Una carpeta por <span>trimestre</span></h1>
  <div class="tree">
    <div class="r" data-in="4.8" data-fx="left">📁 <span style="color:#e8c87a">2027</span></div>
    <div class="r sub" data-in="5.3" data-fx="left">📁 1T · enero a marzo</div>
    <div class="r sub" data-in="5.7" data-fx="left">📁 2T · abril a junio</div>
    <div class="r sub" data-in="6.1" data-fx="left">📁 3T · julio a septiembre</div>
    <div class="r sub" data-in="6.5" data-fx="left">📁 4T · octubre a diciembre</div>
  </div>
</div>

<div class="sc" data-a="8.6" data-b="13.2">
  <div class="pov" data-in="8.7" data-fx="pop">Paso 2</div>
  <h1 class="ww" style="font-size:100px">Separa <span>emitidas</span> y <span>recibidas</span></h1>
  <div class="cols">
    <div class="col e" data-in="10.2" data-fx="up" data-sfx="ding"><div class="ic">📤</div><b>Emitidas</b><small>las que cobras</small></div>
    <div class="col r" data-in="10.7" data-fx="up" data-sfx="ding"><div class="ic">📥</div><b>Recibidas</b><small>las que pagas</small></div>
  </div>
</div>

<div class="sc" data-a="13.2" data-b="18.4">
  <div class="pov" data-in="13.3" data-fx="pop">Paso 3</div>
  <h1 class="ww" style="font-size:100px">Nombra cada archivo <span>igual</span></h1>
  <div class="fn" data-in="14.6" data-fx="pop" data-sfx="none"><span id="fn"></span><span class="cur" id="cur"></span></div>
  <span data-in="14.9" data-fx="none" data-sfx="pop"></span><span data-in="15.1" data-fx="none" data-sfx="pop"></span><span data-in="15.3" data-fx="none" data-sfx="pop"></span><span data-in="15.5" data-fx="none" data-sfx="pop"></span><span data-in="15.7" data-fx="none" data-sfx="pop"></span><span data-in="15.9" data-fx="none" data-sfx="pop"></span><span data-in="16.1" data-fx="none" data-sfx="pop"></span><span data-in="16.3" data-fx="none" data-sfx="pop"></span>
  <div class="lst">
    <div class="it" data-in="17.0" data-fx="left" data-sfx="ding">2027-01-08_Ferretería_86,40.pdf</div>
    <div class="it" data-in="17.3" data-fx="left" data-sfx="none">2027-01-15_Proveedor_242,00.pdf</div>
    <div class="it" data-in="17.6" data-fx="left" data-sfx="none">2027-01-22_Gasoil_74,10.pdf</div>
  </div>
</div>

<div class="sc" data-a="18.4" data-b="21.2">
  <h1 class="ww" style="font-size:104px">¿Y si prefieres <span>no hacerlo a mano?</span></h1>
  <h1 data-in="19.8" data-fx="up" data-sfx="whoosh" style="font-size:72px;margin-top:50px;color:#e0d8cc">En TrimGest subes el PDF y queda <span>en su trimestre.</span></h1>
</div>

<div class="sc cta" data-a="21.2" data-b="99">
  <div data-in="21.3" data-fx="stamp" data-sfx="thud">{LOGO_BIG}</div>
  <h1 data-in="21.7" data-fx="pop" style="font-size:112px;margin-top:40px">Guárdalo <span>📌</span></h1>
  <div class="badge" data-in="22.3" data-fx="pop">Prueba gratis en trimgest.es</div>
</div>
'''

JS = '''window.extra=function(t){
  const s='2027-01-15_Proveedor_242,00.pdf', k=Math.floor(s.length*cl((t-14.9)/1.6));
  const el=document.getElementById('fn'); if(el) el.textContent=s.slice(0,k);
  const c=document.getElementById('cur'); if(c) c.style.opacity=(Math.floor(t*3)%2)?1:0;
};'''

if __name__ == '__main__':
    if sys.argv[1] == 'frames':
        render(ESCENAS, CSS, DUR, [float(x) for x in sys.argv[2:]], JS)
    else:
        render(ESCENAS, CSS, DUR, sys.argv[2], JS)
